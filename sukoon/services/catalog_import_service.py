"""Importing a product spreadsheet (ADR-0043).

Upload → staged rows → the owner's decisions → "Add to stock" → products, then the worklist
where barcodes are scanned on and figures corrected. No Flask import (ADR-0003 §1).

The file format is Sukoon's own (``scripts/prepare_product_import.py`` writes it): columns
``Name, Category, Cost Price, Selling Price, Low Stock Level``; only Name and Selling Price
are required, and header case and spacing don't matter. An optional ``Barcode`` column is
attached to each product, and ``Barcode Source`` = ``matched`` flags a barcode found online
for checking on the shelf (ADR-0048). Other columns are ignored.
"""
from __future__ import annotations

import csv
import io
import re
from collections import defaultdict
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from sqlalchemy.orm import aliased

from sukoon.extensions import db
from sukoon.models import (
    CatalogImport,
    CatalogImportRow,
    Category,
    Product,
    ProductBarcode,
    SaleItem,
    StockMovement,
)
from sukoon.services import inventory_service as inv
from sukoon.services import settings_service

# --- errors ---------------------------------------------------------------------------


class ImportFileError(inv.InventoryError):
    """The upload can't be read as a product list at all."""


# --- reading the file (pure) -----------------------------------------------------------

_SPACES = re.compile(r"\s+")
_ABSURD_PAISA = 1_000_000 * 100  # a million rupees or more is a barcode in the wrong column
_COLUMNS = {
    "name": "name",
    "category": "category",
    "cost price": "cost",
    "selling price": "sell",
    "low stock level": "low",
    "barcode": "barcode",
    "barcode source": "barcode_source",
}
MAX_ROWS = 20_000


def tidy(text: str | None) -> str:
    return _SPACES.sub(" ", (text or "").strip())


def compute_group_key(name: str) -> str:
    return tidy(name).lower()


def compute_price_paisa(raw: str | None) -> int | None:
    """A money figure from the file as exact paisa (ADR-0044: paisa is kept, not rounded away),
    or ``None`` for unknown: blank, unreadable, negative, zero, or so large it is really a
    barcode. Only a third decimal (``1594.233``) is rounded, half-up, to the paisa."""
    text = (raw or "").strip().replace(",", "")
    if not text:
        return None
    try:
        paisa = int((Decimal(text) * 100).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    except InvalidOperation:
        return None
    if paisa <= 0 or paisa >= _ABSURD_PAISA:
        return None
    return paisa


_BARCODE_OK = re.compile(r"[A-Za-z0-9-]{1,32}")
_SCIENTIFIC = re.compile(r"\d+(\.\d+)?[eE][+-]?\d+")


def compute_barcode(raw: str | None) -> tuple[str | None, str | None]:
    """(code, damaged) for one Barcode cell (ADR-0048 §1). The code is kept as written — never
    read as a number, so ``017273502551`` keeps its ``0``. Excel's scientific notation
    (``8.96E+12``), a decimal point, or anything but letters, digits and ``-`` up to 32
    characters can't be a barcode: it comes back as ``damaged`` (the cell as written)."""
    text = tidy(raw)
    if not text:
        return None, None
    if _SCIENTIFIC.fullmatch(text) or not _BARCODE_OK.fullmatch(text):
        return None, text[:40]
    return text, None


def compute_threshold_milli(raw: str | None) -> int | None:
    try:
        value = int(Decimal((raw or "").strip()))
    except (InvalidOperation, ValueError):
        return None
    return value * 1000 if value >= 0 else None


_WORKBOOK_SIGNATURES = (b"PK\x03\x04", b"\xd0\xcf\x11\xe0")  # .xlsx (zip), old .xls (OLE)
_DELIMITERS = (",", ";", "\t")


def decode_upload(data: bytes) -> str:
    """UTF-8 (with or without Excel's byte-order mark); UTF-16 if Excel saved it as "Unicode
    Text"; Windows-1252 if a file was saved by an older Excel. Never fails on a stray byte — a
    mangled character beats a refused file. An Excel workbook is refused by name (ADR-0043:
    no .xlsx reading), since its bytes would otherwise surface as a baffling column error."""
    if data.startswith(_WORKBOOK_SIGNATURES):
        raise ImportFileError(
            "This is an Excel workbook, not a CSV file. In Excel choose File → Save As, pick "
            "“CSV UTF-8 (Comma delimited) (*.csv)”, and upload that file.")
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16", errors="replace")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace")


def _header_index(header: list[str]) -> dict[str, int]:
    index: dict[str, int] = {}
    for i, col in enumerate(header):
        key = _COLUMNS.get(tidy(col).lower())
        if key and key not in index:
            index[key] = i
    return index


def _choose_delimiter(first_line: str) -> str:
    """Comma, or semicolon / tab — what Excel writes when Windows' list separator isn't a
    comma, or for "Text (Tab delimited)". The one that finds the most Sukoon columns wins."""
    def found(sep: str) -> int:
        return len(_header_index(next(csv.reader([first_line], delimiter=sep), [])))
    return max(_DELIMITERS, key=found)  # ties keep the comma (first)


@dataclass(frozen=True)
class ParsedRow:
    line_no: int
    name: str
    category: str | None
    cost_price_paisa: int | None
    sell_price_paisa: int | None
    low_stock_threshold_milli: int | None
    source_cost: str | None
    source_sell: str | None
    barcode: str | None = None
    barcode_damaged: str | None = None  # the cell as written, when it wasn't a barcode
    barcode_unverified: bool = False  # Barcode Source = matched (ADR-0048 §4)

    def same_values(self, other: ParsedRow) -> bool:
        return (
            (self.category or "").lower() == (other.category or "").lower()
            and self.cost_price_paisa == other.cost_price_paisa
            and self.sell_price_paisa == other.sell_price_paisa
            and self.low_stock_threshold_milli == other.low_stock_threshold_milli
        )


def parse_rows(text: str) -> list[ParsedRow]:
    try:
        return _parse_rows(text)
    except csv.Error as exc:  # e.g. a stray quote; a refusal, never a crash
        raise ImportFileError(
            "This file can't be read as a CSV product list. Open it in Excel and save it "
            "again as “CSV UTF-8 (Comma delimited) (*.csv)”.") from exc


def _parse_rows(text: str) -> list[ParsedRow]:
    first_line = text.split("\n", 1)[0]
    reader = csv.reader(io.StringIO(text), delimiter=_choose_delimiter(first_line))
    header = next(reader, None)
    if not header:
        raise ImportFileError("The file is empty.")
    index = _header_index(header)
    missing = [label for label, key in (("Name", "name"), ("Selling Price", "sell"))
               if key not in index]
    if missing:
        seen = ", ".join(f"“{tidy(c)[:40]}”" for c in header[:8] if tidy(c)) or "nothing"
        raise ImportFileError(
            "This doesn't look like a Sukoon product file: no "
            + " or ".join(f"“{m}”" for m in missing) + " column. The first row reads "
            + seen + "; it should be Name, Category, Cost Price, Selling Price, "
            "Low Stock Level.")

    def cell(record: list[str], key: str) -> str:
        i = index.get(key)
        return record[i] if i is not None and i < len(record) else ""

    rows: list[ParsedRow] = []
    for line_no, record in enumerate(reader, start=2):
        if not any(c.strip() for c in record):
            continue  # blank line
        if len(rows) >= MAX_ROWS:
            raise ImportFileError(f"The file has more than {MAX_ROWS:,} products.")
        cost_raw, sell_raw = cell(record, "cost").strip(), cell(record, "sell").strip()
        barcode, damaged = compute_barcode(cell(record, "barcode"))
        rows.append(ParsedRow(
            line_no=line_no,
            name=tidy(cell(record, "name"))[:255],
            category=tidy(cell(record, "category"))[:120] or None,
            cost_price_paisa=compute_price_paisa(cost_raw),
            sell_price_paisa=compute_price_paisa(sell_raw),
            low_stock_threshold_milli=compute_threshold_milli(cell(record, "low")),
            source_cost=cost_raw[:32] or None,
            source_sell=sell_raw[:32] or None,
            barcode=barcode,
            barcode_damaged=damaged,
            barcode_unverified=(barcode is not None
                                and tidy(cell(record, "barcode_source")).lower() == "matched"),
        ))
    if not rows:
        raise ImportFileError("The file has a header but no products.")
    return rows


def compute_initial_statuses(rows: list[ParsedRow]) -> list[tuple[str, str | None]]:
    """(status, skip_reason) per row, in order (ADR-0043 §2). Same-named rows that are
    identical collapse onto the first; same-named rows that differ wait for the owner."""
    out: list[tuple[str, str | None]] = [("", None)] * len(rows)
    groups: dict[str, list[int]] = defaultdict(list)
    for i, r in enumerate(rows):
        if not r.name:
            out[i] = ("skipped", "No name")
            continue
        groups[compute_group_key(r.name)].append(i)
    for members in groups.values():
        first = rows[members[0]]
        if len(members) > 1 and not all(first.same_values(rows[i]) for i in members[1:]):
            for i in members:
                out[i] = ("choose", None)
            continue
        out[members[0]] = _priced_status(first.sell_price_paisa)
        for i in members[1:]:
            out[i] = ("skipped", f"Same as line {first.line_no}")
    return out


def _priced_status(sell_price_paisa: int | None) -> tuple[str, None]:
    return ("needs_price" if sell_price_paisa is None else "ready", None)


def compute_cost_above_price(row) -> bool:
    return (row.cost_price_paisa is not None and row.sell_price_paisa is not None
            and row.cost_price_paisa > row.sell_price_paisa)


def compute_cost_was_rounded(row) -> bool:
    if row.source_cost is None or row.cost_price_paisa is None:
        return False
    try:
        return Decimal(row.source_cost.replace(",", "")) * 100 != row.cost_price_paisa
    except InvalidOperation:
        return False


# --- the batch ---------------------------------------------------------------------------

def compute_barcode_notes(rows: list[ParsedRow], taken: dict[str, str]
                           ) -> list[tuple[str | None, str | None]]:
    """(barcode to keep, note) per row, in order (ADR-0048 §2). ``taken`` maps barcodes already
    in Sukoon to their product's name. A damaged cell, a barcode already on a product, and a
    barcode an earlier line of the file already has are not kept — each with its reason, so
    nothing is lost silently. UPC-A and EAN-13 twins count as one code (§6). An earlier line of
    the *same name* carrying the same barcode is a repeat of one product, not a clash: that
    barcode goes onto the product with the earlier line, so nothing is listed."""
    seen: dict[str, tuple[int, str]] = {}
    out: list[tuple[str | None, str | None]] = []
    for r in rows:
        if r.barcode_damaged:
            out.append((None, f"Barcode damaged in the file ({r.barcode_damaged}) — not attached"))
            continue
        if r.barcode is None:
            out.append((None, None))
            continue
        variants = inv.compute_barcode_variants(r.barcode)
        owner = next((taken[v] for v in variants if v in taken), None)
        earlier = next((seen[v] for v in variants if v in seen), None)
        if owner is not None:
            out.append((None, f"Barcode {r.barcode} already on {owner}"[:160]))
        elif earlier is not None and earlier[1] == compute_group_key(r.name):
            out.append((None, None))
        elif earlier is not None:
            out.append((None, f"Barcode {r.barcode} also on line {earlier[0]} — not attached"))
        else:
            for v in variants:
                seen[v] = (r.line_no, compute_group_key(r.name))
            out.append((r.barcode, None))
    return out


def _taken_barcodes(codes) -> dict[str, str]:
    """Barcodes (and their UPC-A/EAN-13 twins) already in Sukoon -> the product's name."""
    wanted = sorted({v for c in codes if c for v in inv.compute_barcode_variants(c)})
    taken: dict[str, str] = {}
    for chunk in _chunks(wanted):
        for code, name in db.session.execute(
                db.select(ProductBarcode.barcode, Product.name)
                .join(Product, Product.id == ProductBarcode.product_id)
                .where(ProductBarcode.barcode.in_(chunk))):
            taken[code] = name
    return taken


def create_import(*, filename: str, data: bytes, user_id: int) -> CatalogImport:
    rows = parse_rows(decode_upload(data))
    batch = CatalogImport(filename=(filename or "products.csv")[:255],
                          created_by_user_id=user_id)
    db.session.add(batch)
    barcodes = compute_barcode_notes(rows, _taken_barcodes(r.barcode for r in rows))
    for parsed, (status, reason), (barcode, note) in zip(
            rows, compute_initial_statuses(rows), barcodes, strict=True):
        batch.rows.append(CatalogImportRow(
            line_no=parsed.line_no,
            name=parsed.name or "(no name)",
            group_key=compute_group_key(parsed.name),
            category_name=parsed.category,
            cost_price_paisa=parsed.cost_price_paisa,
            sell_price_paisa=parsed.sell_price_paisa,
            low_stock_threshold_milli=parsed.low_stock_threshold_milli,
            source_cost=parsed.source_cost,
            source_sell=parsed.source_sell,
            status=status,
            skip_reason=reason,
            barcode=barcode,
            barcode_unverified=parsed.barcode_unverified and barcode is not None,
            barcode_note=note,
        ))
    db.session.commit()
    return batch


def list_imports() -> list[CatalogImport]:
    return list(db.session.scalars(
        db.select(CatalogImport).order_by(CatalogImport.created_at.desc(), CatalogImport.id.desc())
    ))


def get_import(import_id: int) -> CatalogImport | None:
    return db.session.get(CatalogImport, import_id)


def get_row(batch: CatalogImport, row_id: int) -> CatalogImportRow | None:
    row = db.session.get(CatalogImportRow, row_id)
    return row if row is not None and row.import_id == batch.id else None


def _rows(batch: CatalogImport, *statuses: str):
    stmt = db.select(CatalogImportRow).where(CatalogImportRow.import_id == batch.id)
    if statuses:
        stmt = stmt.where(CatalogImportRow.status.in_(statuses))
    return db.session.scalars(stmt.order_by(CatalogImportRow.line_no))


def compute_summary(batch: CatalogImport) -> dict:
    counts = dict(db.session.execute(
        db.select(CatalogImportRow.status, db.func.count())
        .where(CatalogImportRow.import_id == batch.id)
        .group_by(CatalogImportRow.status)
    ).all())
    groups = db.session.scalar(
        db.select(db.func.count(db.distinct(CatalogImportRow.group_key)))
        .where(CatalogImportRow.import_id == batch.id, CatalogImportRow.status == "choose")
    )
    return {
        "total": sum(counts.values()),
        "ready": counts.get("ready", 0),
        "choose_rows": counts.get("choose", 0),
        "choose_groups": int(groups or 0),
        "needs_price": counts.get("needs_price", 0),
        "skipped": counts.get("skipped", 0),
        "imported": counts.get("imported", 0),
        "barcodes_not_attached": db.session.scalar(
            db.select(db.func.count()).select_from(CatalogImportRow).where(
                CatalogImportRow.import_id == batch.id, _not_attached())) or 0,
    }


def groups_to_choose(batch: CatalogImport) -> list[list[CatalogImportRow]]:
    groups: dict[str, list[CatalogImportRow]] = {}
    for row in _rows(batch, "choose"):
        groups.setdefault(row.group_key, []).append(row)
    return list(groups.values())


def rows_with_status(batch: CatalogImport, status: str, *, query: str | None = None
                     ) -> list[CatalogImportRow]:
    """Rows in one state; ``query`` narrows by name, or by barcode (its UPC-A/EAN-13 twin
    too) — how an Admin finds a parked row to price ahead of the counter (ADR-0050 §7)."""
    if not (query and query.strip()):
        return list(_rows(batch, status))
    q = query.strip()
    stmt = (db.select(CatalogImportRow)
            .where(CatalogImportRow.import_id == batch.id, CatalogImportRow.status == status,
                   db.or_(CatalogImportRow.name.ilike(f"%{q}%"),
                          CatalogImportRow.barcode.in_(inv.compute_barcode_variants(q))))
            .order_by(CatalogImportRow.line_no))
    return list(db.session.scalars(stmt))


def _not_attached():
    """A row whose barcode is not on any product, with the reason (ADR-0048 §2)."""
    return db.and_(CatalogImportRow.barcode_note.is_not(None),
                   CatalogImportRow.barcode_product_id.is_(None))


def rows_barcode_not_attached(batch: CatalogImport) -> list[CatalogImportRow]:
    return list(db.session.scalars(
        db.select(CatalogImportRow)
        .where(CatalogImportRow.import_id == batch.id, _not_attached())
        .order_by(CatalogImportRow.line_no)))


def ready_rows_flagged(batch: CatalogImport) -> list[CatalogImportRow]:
    """Ready rows whose cost is above their price — imported as "Needs completing"."""
    return [r for r in _rows(batch, "ready") if compute_cost_above_price(r)]


# --- the owner's decisions ---------------------------------------------------------------

def choose_from_group(batch: CatalogImport, group_key: str, keep_row_ids: set[int]) -> int:
    """Keep the ticked rows of one undecided group, skip the rest. Returns how many were kept."""
    members = [r for r in _rows(batch, "choose") if r.group_key == group_key]
    if not members:
        raise inv.ValidationError("That group has already been decided.")
    kept = [r for r in members if r.id in keep_row_ids]
    lines = ", ".join(str(r.line_no) for r in kept)
    for r in members:
        if r in kept:
            r.status, r.skip_reason = _priced_status(r.sell_price_paisa)
        else:
            r.status = "skipped"
            r.skip_reason = f"Not kept — you kept line {lines}" if kept else "Not kept"
    db.session.commit()
    return len(kept)


def set_row_price(row: CatalogImportRow, sell_price_paisa: int | None) -> None:
    if row.status != "needs_price":
        raise inv.ValidationError("That row already has a price.")
    if sell_price_paisa is None or sell_price_paisa <= 0:
        raise inv.ValidationError("Enter a selling price above Rs 0.", field="sell_price")
    row.sell_price_paisa = inv.validate_price(sell_price_paisa, field="Selling price")
    row.status = "ready"
    db.session.commit()


def skip_row(row: CatalogImportRow) -> None:
    if row.status == "imported":
        raise inv.ValidationError("That row is already a product.")
    row.status, row.skip_reason = "skipped", "Skipped by you"
    db.session.commit()


def restore_row(row: CatalogImportRow) -> None:
    if row.status != "skipped":
        raise inv.ValidationError("Only a skipped row can be brought back.")
    if not row.name or row.name == "(no name)":
        raise inv.ValidationError("A row with no name can't be imported.")
    row.status, row.skip_reason = _priced_status(row.sell_price_paisa)
    db.session.commit()


# --- turning rows into products ------------------------------------------------------------

def add_ready_to_stock(batch: CatalogImport, *, user_id: int) -> int:
    """Every ready row becomes a product, with its barcode, in one transaction: all or nothing
    (ADR-0043 §2/§3, ADR-0048 §3)."""
    rows = list(_rows(batch, "ready"))
    if not rows:
        return 0
    try:
        _make_products(rows, user_id=user_id)
        _attach_barcodes(batch, user_id=user_id)
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    return len(rows)


def _make_products(rows: list[CatalogImportRow], *, user_id: int) -> list[Product]:
    """Ready rows -> products, flushed, not committed (the caller owns the transaction).

    Written for thousands of rows at once: the SKU counter is read and written once (the same
    numbering ``inventory_service.allocate_sku`` gives, ADR-0018), and products are flushed
    together rather than one by one."""
    categories = {c.name.lower(): c for c in db.session.scalars(db.select(Category))}
    for name in {r.category_name for r in rows if r.category_name}:
        if name.lower() not in categories:
            categories[name.lower()] = Category(name=name)
            db.session.add(categories[name.lower()])
    db.session.flush()  # new categories' ids, before products point at them

    seq = settings_service.get_int(inv.SKU_SEQ_KEY, 1)
    products = []
    for row in rows:
        category = categories.get(row.category_name.lower()) if row.category_name else None
        product = Product(
            name=row.name,
            sku=f"{inv.compute_category_prefix(category)}-{seq:04d}",
            category_id=category.id if category is not None else None,
            cost_price_paisa=row.cost_price_paisa,
            sell_price_paisa=row.sell_price_paisa,
            low_stock_threshold_milli=row.low_stock_threshold_milli,
            created_by_user_id=user_id,
        )
        seq += 1
        product.is_provisional = (inv.compute_is_provisional(product)
                                  or compute_cost_above_price(row))
        row.product = product
        row.status, row.skip_reason = "imported", None
        products.append(product)
    settings_service.set(inv.SKU_SEQ_KEY, seq)
    db.session.flush()
    return products


_DUPLICATE_REASONS = ("Same as line", "Not kept")  # compute_initial_statuses, choose_from_group


def _attach_barcodes(batch: CatalogImport, *, user_id: int) -> int:
    """Put the batch's waiting barcodes onto their products, flushed, not committed
    (ADR-0048 §2–§3). An imported row's barcode goes on its own product. A row left out as a
    copy of a same-name row ("Same as line…", "Not kept…") gives its barcode to the one product
    its group became; if the owner kept several, there is no telling which, so it is listed
    instead. Each barcode is checked again here: it may have been scanned onto a product since
    the upload. Returns how many were attached."""
    waiting = list(db.session.scalars(
        db.select(CatalogImportRow).where(
            CatalogImportRow.import_id == batch.id,
            CatalogImportRow.barcode.is_not(None),
            CatalogImportRow.barcode_product_id.is_(None),
            CatalogImportRow.status.in_(("imported", "skipped")))))
    if not waiting:
        return 0
    imported_by_group: dict[str, list[CatalogImportRow]] = defaultdict(list)
    for r in _rows(batch, "imported"):
        imported_by_group[r.group_key].append(r)
    taken = _taken_barcodes(r.barcode for r in waiting)
    attached = 0
    for row in waiting:
        if row.status == "imported":
            target = row.product
        elif row.skip_reason and row.skip_reason.startswith(_DUPLICATE_REASONS):
            kept = [r for r in imported_by_group.get(row.group_key, []) if r.product is not None]
            if len(kept) > 1:
                row.barcode_note = "Not attached — you kept more than one row with this name"
                continue
            target = kept[0].product if kept else None
        else:
            continue
        if target is None:
            continue  # its group isn't in stock yet; attached when it is
        variants = inv.compute_barcode_variants(row.barcode)
        owner = next((taken[v] for v in variants if v in taken), None)
        if owner is not None:
            row.barcode_note = f"Barcode {row.barcode} already on {owner}"[:160]
            continue
        db.session.add(ProductBarcode(product_id=target.id, barcode=row.barcode,
                                      created_by_user_id=user_id))
        row.barcode_product_id = target.id
        row.barcode_note = None
        for v in variants:
            taken[v] = target.name
        attached += 1
    db.session.flush()
    return attached


def undo_import(batch: CatalogImport) -> tuple[int, int]:
    """Delete the batch's products that have never been sold or counted; deactivate the rest
    (the ordinary delete rule). Rows of deleted products go back to waiting. Returns
    (deleted, deactivated)."""
    product_ids = list(db.session.scalars(
        db.select(CatalogImportRow.product_id).where(
            CatalogImportRow.import_id == batch.id, CatalogImportRow.status == "imported",
            CatalogImportRow.product_id.is_not(None))))
    used: set[int] = set()
    for chunk in _chunks(product_ids):
        used |= set(db.session.scalars(
            db.select(SaleItem.product_id).where(SaleItem.product_id.in_(chunk))))
        used |= set(db.session.scalars(
            db.select(StockMovement.product_id).where(StockMovement.product_id.in_(chunk))))
    unused = [pid for pid in product_ids if pid not in used]
    back_to_waiting = db.case((CatalogImportRow.sell_price_paisa.is_(None), "needs_price"),
                              else_="ready")
    try:
        for chunk in _chunks(unused):
            db.session.execute(
                db.update(CatalogImportRow)
                .where(CatalogImportRow.import_id == batch.id,
                       CatalogImportRow.product_id.in_(chunk))
                .values(product_id=None, status=back_to_waiting, skip_reason=None),
                execution_options={"synchronize_session": False})
            # ADR-0048 §5: the barcodes go with the products, and wait on their rows again
            db.session.execute(
                db.update(CatalogImportRow)
                .where(CatalogImportRow.barcode_product_id.in_(chunk))
                .values(barcode_product_id=None),
                execution_options={"synchronize_session": False})
            db.session.execute(db.delete(ProductBarcode).where(ProductBarcode.product_id.in_(chunk)))
            db.session.execute(db.delete(Product).where(Product.id.in_(chunk)))
        for chunk in _chunks(sorted(used)):
            db.session.execute(db.update(Product).where(Product.id.in_(chunk))
                               .values(is_active=False))
            # a scan finds nothing, rather than a product that has left the catalogue
            db.session.execute(db.update(ProductBarcode)
                               .where(ProductBarcode.product_id.in_(chunk))
                               .values(is_active=False))
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    db.session.expire_all()
    return len(unused), len(used)


def _chunks(ids: list[int], size: int = 500):
    for i in range(0, len(ids), size):
        yield ids[i:i + size]


# --- the worklist ------------------------------------------------------------------------

WORKLIST_FILTERS = ("no_barcode", "check_barcode", "needs_completing", "all")


def _has_barcode():
    return db.exists().where(ProductBarcode.product_id == Product.id,
                             ProductBarcode.is_active.is_(True))


def _barcode_to_check():
    """The product carries a barcode found online that nobody has checked yet (ADR-0048 §4)."""
    flagged = aliased(CatalogImportRow)  # not the worklist's own import row
    return db.exists().where(flagged.barcode_product_id == Product.id,
                             flagged.barcode_unverified.is_(True))


def list_worklist(batch: CatalogImport, *, show: str = "no_barcode", query: str | None = None,
                  limit: int = 25, offset: int = 0
                  ) -> tuple[list[tuple[CatalogImportRow, Product]], int]:
    stmt = (db.select(CatalogImportRow, Product)
            .join(Product, Product.id == CatalogImportRow.product_id)
            .where(CatalogImportRow.import_id == batch.id, Product.is_active.is_(True)))
    if show == "no_barcode":
        stmt = stmt.where(~_has_barcode())
    elif show == "check_barcode":
        stmt = stmt.where(_barcode_to_check())
    elif show == "needs_completing":
        stmt = stmt.where(Product.is_provisional.is_(True))
    if query and query.strip():
        q = query.strip()
        stmt = stmt.where(db.or_(
            Product.name.ilike(f"%{q}%"),
            Product.id.in_(db.select(ProductBarcode.product_id).where(
                ProductBarcode.barcode.in_(inv.compute_barcode_variants(q))))))
    total = db.session.scalar(db.select(db.func.count()).select_from(stmt.subquery()))
    rows = db.session.execute(
        stmt.order_by(CatalogImportRow.line_no).limit(limit).offset(offset)).all()
    return [(r, p) for r, p in rows], int(total or 0)


def compute_worklist_counts(batch: CatalogImport) -> dict:
    base = (db.select(db.func.count()).select_from(CatalogImportRow)
            .join(Product, Product.id == CatalogImportRow.product_id)
            .where(CatalogImportRow.import_id == batch.id, Product.is_active.is_(True)))
    return {
        "all": db.session.scalar(base) or 0,
        "no_barcode": db.session.scalar(base.where(~_has_barcode())) or 0,
        "check_barcode": db.session.scalar(base.where(_barcode_to_check())) or 0,
        "needs_completing": db.session.scalar(base.where(Product.is_provisional.is_(True))) or 0,
    }


def save_worklist_product(product: Product, *, name: str | None, category_id: int | None,
                          cost_price_paisa: int | None, sell_price_paisa: int | None,
                          low_stock_threshold_milli: int | None, barcode: str | None,
                          user_id: int, stock_milli: int | None = None) -> ProductBarcode | None:
    """One worklist row saved: the figures, the shelf count, then the scanned barcode. A barcode
    that belongs to another product is refused before anything is changed. The caller has
    already checked permission and step-up for a changed selling price (ADR-0008).

    ``stock_milli`` is what is on the shelf now. If it differs from Sukoon's level it is
    recorded as a count (a ``correction`` movement) — since ADR-0047 nothing can be sold until
    it has stock, so scanning an item on and counting it are one motion."""
    code = (barcode or "").strip()
    to_check = _unchecked_rows(product)
    confirmed: list[CatalogImportRow] = []
    if code:
        match = inv.find_barcode(code)
        if match is not None:
            if match.product_id == product.id:
                # scanned onto the product it is already on; if that was a barcode found
                # online, the shelf has now confirmed it (ADR-0048 §4)
                code = ""
                confirmed = [r for r in to_check if r.barcode == match.barcode]
            else:
                owner = db.session.get(Product, match.product_id)
                raise inv.DuplicateBarcodeError(
                    f"Barcode {code} already belongs to {owner.name}.")
    if category_id is not None and db.session.get(Category, category_id) is None:
        raise inv.ValidationError("Choose a category from the list.", field="category_id")
    if stock_milli is not None:
        if stock_milli < 0:
            raise inv.ValidationError("Stock can't be negative.", field="stock")
        inv.validate_quantity_milli(stock_milli, allows_fractional=product.allows_fractional,
                                    field="stock")
    inv.update_product(
        product,
        name=name,
        sell_price_paisa=sell_price_paisa,
        cost_price_paisa=cost_price_paisa,
        category_id=category_id,
        low_stock_threshold_milli=low_stock_threshold_milli,
    )
    if stock_milli is not None and stock_milli != product.stock_quantity_milli:
        inv.apply_stock_movement(product=product, movement_type="correction",
                                 quantity_milli=stock_milli,
                                 reason="Counted on the import worklist", user_id=user_id)
    if confirmed:
        for r in confirmed:  # only the code that was scanned; any other stays to be checked
            r.barcode_unverified = False
        db.session.commit()
    if code:
        # a different barcode scanned onto a product whose online one was never confirmed: the
        # pack in hand wins, and the online one stops ringing it up (ADR-0048 §4). The route
        # names what was switched off (``barcodes_to_check`` before and after).
        for r in to_check:
            old = inv.find_barcode(r.barcode)
            if old is not None and old.product_id == product.id:
                old.is_active = False
            r.barcode_unverified = False
        return inv.assign_barcode(product=product, code=code, user_id=user_id)
    return None


def _unchecked_rows(product: Product) -> list[CatalogImportRow]:
    return list(db.session.scalars(db.select(CatalogImportRow).where(
        CatalogImportRow.barcode_product_id == product.id,
        CatalogImportRow.barcode_unverified.is_(True))))


def barcodes_to_check(product: Product) -> list[str]:
    """The barcodes found online on this product that nobody has checked yet."""
    return [r.barcode for r in _unchecked_rows(product)]


# --- a parked row priced at the till (ADR-0050) -------------------------------------------

def find_parked_row(code: str) -> CatalogImportRow | None:
    """The newest row waiting for a selling price whose barcode is ``code`` or its UPC-A/
    EAN-13 twin. Barcodes only: a typed name never reaches a parked row."""
    variants = inv.compute_barcode_variants(code)
    if not variants:
        return None
    return db.session.scalar(
        db.select(CatalogImportRow)
        .where(CatalogImportRow.status == "needs_price",
               CatalogImportRow.barcode.in_(variants))
        .order_by(CatalogImportRow.id.desc()).limit(1))


def price_parked_row(row: CatalogImportRow, *, sell_price_paisa: int | None,
                     cost_price_paisa: int | None, approved_by_user_id: int) -> Product:
    """Price one parked row and make it a product with its barcode, in one transaction
    (ADR-0050 §4). The caller has already checked the approver's password and permissions."""
    if row.status != "needs_price":
        raise inv.ValidationError(f"{row.name} has already been priced.")
    if sell_price_paisa is None or sell_price_paisa <= 0:
        raise inv.ValidationError("Enter a selling price above Rs 0.", field="sell_price")
    sell = inv.validate_price(sell_price_paisa, field="Selling price")
    cost = (inv.validate_price(cost_price_paisa, field="Cost price")
            if cost_price_paisa is not None and cost_price_paisa > 0 else None)
    try:
        row.sell_price_paisa = sell
        if cost is not None:
            row.cost_price_paisa = cost
        (product,) = _make_products([row], user_id=approved_by_user_id)
        _attach_barcodes(row.batch, user_id=approved_by_user_id)
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    return product


# --- labels for shop codes (spec §C, ADR-0010) -----------------------------------------------

LABELS_PER_PDF = 480  # 20 A4 sheets of 24: a PDF that renders in seconds, a stack that prints


def _shop_code_stmt(batch: CatalogImport):
    """Active ``200…`` shop codes (EAN-13, made for labels) on this batch's active products."""
    return (db.select(ProductBarcode, Product)
            .join(Product, Product.id == ProductBarcode.product_id)
            .join(CatalogImportRow, CatalogImportRow.product_id == Product.id)
            .where(CatalogImportRow.import_id == batch.id,
                   ProductBarcode.is_active.is_(True), Product.is_active.is_(True),
                   ProductBarcode.barcode.like("200%"),
                   db.func.length(ProductBarcode.barcode) == 13))


def compute_shop_code_label_counts(batch: CatalogImport) -> list[tuple[int | None, str, int]]:
    """(category id, category name, labels) for the batch's shop codes — print a shelf at a
    time rather than thousands of labels at once."""
    sub = _shop_code_stmt(batch).with_only_columns(Product.category_id).subquery()
    counts = db.session.execute(
        db.select(sub.c.category_id, db.func.count()).group_by(sub.c.category_id)).all()
    names = {c.id: c.name for c in db.session.scalars(db.select(Category))}
    out = [(cid, names.get(cid, "No category"), n) for cid, n in counts]
    return sorted(out, key=lambda t: t[1].lower())


def list_shop_code_labels(batch: CatalogImport, *, category_id: int | None, start: int = 0,
                          limit: int = LABELS_PER_PDF) -> list[tuple[str, str, int]]:
    """(barcode, product name, price) for one category's shop codes, by name."""
    stmt = _shop_code_stmt(batch)
    stmt = stmt.where(Product.category_id.is_(None) if category_id is None
                      else Product.category_id == category_id)
    rows = db.session.execute(stmt.order_by(Product.name, ProductBarcode.barcode)
                              .offset(max(start, 0)).limit(limit)).all()
    return [(b.barcode, p.name, b.price_override_paisa or p.sell_price_paisa) for b, p in rows]


def product_has_barcode(product: Product) -> bool:
    return any(b.is_active for b in product.barcodes)
