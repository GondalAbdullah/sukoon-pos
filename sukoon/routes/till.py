"""The Till — cart, payment, invoice, Sale Complete (Development Specification
Phase 3).

Thin by construction (ADR-0003 §2): this module marshals the session cart to and
from ``sales_service`` and renders. Every line total, the subtotal, the invoice
number, the stock deduction and the ledger entry are decided in
``sales_service`` / ``pricing``, never here.

The cart lives in the signed session for v1. A sealed-pack line carries a
stepper quantity; a loose line (``allows_fractional``) is added with **no**
quantity and sits in a 'needs weight' state until the cashier types a weight or a
rupee amount (ADR-0005, context.md §4b). Checkout is blocked while any line is
unweighed.
"""
from __future__ import annotations

import io
from datetime import UTC, datetime

from flask import (
    Blueprint,
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    send_file,
    session,
    url_for,
)
from flask_login import current_user, login_required

from sukoon.extensions import db
from sukoon.models import CatalogImportRow, Customer, Product, Sale
from sukoon.routes.guards import permission_required
from sukoon.services import auth_service, khata_service, ledger, money, pricing, sales_service
from sukoon.services import catalog_import_service as imp
from sukoon.services import inventory_service as inv
from sukoon.services.auth_service import role_has_permission
from sukoon.services.receipts import service as receipts
from sukoon.services.sales_service import CartLine

bp = Blueprint("till", __name__, url_prefix="/till")

_CART_KEY = "cart"

# A till's name is a property of the physical PC/browser, not of whoever is
# signed in on it — kept in a plain long-lived cookie, not the signed Flask
# session (ADR-0023). Nothing server-side registers or polls it.
_TERMINAL_COOKIE = "sukoon_terminal"
_TERMINAL_COOKIE_MAX_AGE = 60 * 60 * 24 * 365  # 1 year


def _terminal_label() -> str | None:
    return request.cookies.get(_TERMINAL_COOKIE) or None


# --- session cart plumbing ------------------------------------------------


def _cart() -> list[dict]:
    return session.get(_CART_KEY, [])


def _save(cart: list[dict]) -> None:
    session[_CART_KEY] = cart
    session.modified = True


def _rupees_to_paisa(raw: str | None) -> int | None:
    """Exact (ADR-0044). Unreadable input is ``None``; the caller's own rule then refuses it."""
    try:
        return money.parse_rupees(raw)
    except ValueError:
        return None


def _weight_to_milli(raw: str | None) -> int | None:
    if raw is None or raw.strip() == "":
        return None
    try:
        return round(float(raw) * 1000)
    except ValueError:
        return None


def _to_cartline(row: dict) -> CartLine | None:
    product = db.session.get(Product, row["product_id"])
    if product is None or not product.is_active:
        return None
    return CartLine(
        product=product,
        quantity_milli=row["quantity_milli"],
        unit_price_paisa=row["unit_price_paisa"],
        quantity_source=row["quantity_source"],
        typed_amount_paisa=row.get("typed_amount_paisa"),
        product_barcode_id=row.get("product_barcode_id"),
    )


_PICK_LIMIT = 20


def _resolve(code: str) -> tuple[Product, int, int | None] | None:
    """A scanned code or a typed fragment -> (product, unit_price, barcode_id).
    Barcode first (ADR-0009 resolver), then a unique name/SKU match. Several matches are
    not resolved here: the till lists them to pick from (ADR-0047 §2)."""
    match = inv.resolve_barcode(code)
    if match is not None:
        return match.product, match.unit_price_paisa, match.product_barcode.id
    rows, total = inv.list_products(query=code, limit=2)
    if total == 1:
        return rows[0], rows[0].sell_price_paisa, None
    return None


# --- whose Khata (Phase 4, ADR-0026) ------------------------------------------

_CUSTOMER_KEY = "till_customer_id"  # also set by khata.new(return=till)


def _till_customer() -> Customer | None:
    cid = session.get(_CUSTOMER_KEY)
    if cid is None:
        return None
    customer = db.session.get(Customer, cid)
    if customer is None or not customer.is_active:
        session.pop(_CUSTOMER_KEY, None)
        return None
    return customer


# --- stock limits (ADR-0025, ADR-0047, ADR-0049) -------------------------------------

def _fmt_qty(milli: int, unit: str) -> str:
    return f"{milli / 1000:g} {unit}"


def _room_milli(cart: list[dict], product: Product, *, exclude: int | None = None) -> int | None:
    """How much more of ``product`` the cart may take: its stock level less what the cart
    already holds — or None when nobody has ever counted it, so a 0 means "unknown", not
    "none" (ADR-0049, restoring ADR-0025 §3). ``exclude`` leaves one row out of the sum, for
    re-setting that row's own quantity."""
    if product.id not in inv.counted_product_ids([product.id]):
        return None
    in_cart = sum(
        r["quantity_milli"] or 0
        for i, r in enumerate(cart)
        if r["product_id"] == product.id and i != exclude
    )
    return product.stock_quantity_milli - in_cart


def _refuse_no_room(product: Product) -> None:
    if product.stock_quantity_milli <= 0:
        flash(f"{product.name} is out of stock.", "error")
    else:
        flash(
            f"Only {_fmt_qty(product.stock_quantity_milli, product.unit_label)} of "
            f"{product.name} in stock, and the cart already has all of it.",
            "error",
        )


# --- the till screen ----------------------------------------------------


@bp.route("/")
@login_required
@permission_required("sale.ring")
def index():
    lines: list[CartLine] = []
    kept: list[dict] = []
    for row in _cart():
        line = _to_cartline(row)
        if line is None:
            flash("An item left the catalogue and was removed from the cart.", "error")
            continue
        kept.append(row)
        lines.append(line)
    if len(kept) != len(_cart()):
        _save(kept)

    summary = sales_service.summarize_cart(lines)

    # ADR-0047 §2: a typed name that matched several products — list them to choose from.
    pick = None
    pick_query = (request.args.get("pick") or "").strip()
    if pick_query:
        matches, total = inv.list_products(query=pick_query, limit=_PICK_LIMIT)
        pick = {"query": pick_query, "matches": matches, "total": total}

    # ADR-0050: a scanned barcode found a parked import row — ask for its price.
    parked = None
    parked_id = request.args.get("price", type=int)
    if parked_id:
        row = db.session.get(CatalogImportRow, parked_id)
        if row is not None and row.status == "needs_price":
            parked = row

    # ADR-0025 / ADR-0049: what the + button and the weigh box may still take, per row.
    # A never-counted product is not capped.
    counted = inv.counted_product_ids(
        [line.product.id for line in lines] + [p.id for p in (pick or {}).get("matches", [])])
    in_cart: dict[int, int] = {}
    for row in kept:
        pid = row["product_id"]
        in_cart[pid] = in_cart.get(pid, 0) + (row["quantity_milli"] or 0)
    stock = []
    for row, line in zip(kept, lines, strict=True):
        if line.product.id not in counted:
            stock.append({"capped": False, "at_limit": False, "room_milli": None,
                          "uncounted": True})
            continue
        room = line.product.stock_quantity_milli - in_cart[line.product.id]
        stock.append({
            "capped": True,
            "at_limit": room < 1000 if row["quantity_source"] == "stepper" else room <= 0,
            "room_milli": max(room, 0),
            # what this row alone could be set to (the weigh box's ceiling)
            "row_max_milli": max(room + (row["quantity_milli"] or 0), 0),
            "level_milli": line.product.stock_quantity_milli,
        })

    customer = _till_customer()
    credit = None
    if customer is not None:
        credit = {
            "balance": ledger.describe_balance(customer.balance_paisa),
            "after_paisa": customer.balance_paisa + summary.total_paisa,
            "over_by_paisa": ledger.compute_over_limit(
                customer.balance_paisa, summary.total_paisa, customer.credit_limit_paisa
            ),
        }

    return render_template(
        "till/till.html",
        till_customer=customer,
        credit=credit,
        can_open_khata=role_has_permission(current_user.role, "customer.create"),
        is_admin_approver=role_has_permission(current_user.role, "khata.override_limit"),
        rows=kept,
        stock=stock,
        lines=lines,
        summary=summary,
        line_totals=summary.line_totals_paisa,
        pick=pick,
        counted_ids=counted,
        parked=parked,
        terminal_label=_terminal_label(),
    )


@bp.route("/terminal", methods=["POST"])
@login_required
@permission_required("sale.ring")
def set_terminal():
    """Name (or rename) this till (ADR-0023). A label, not a registration —
    nothing server-side tracks which tills exist."""
    label = (request.form.get("label") or "").strip()[:32]
    resp = redirect(url_for("till.index"))
    if label:
        resp.set_cookie(
            _TERMINAL_COOKIE, label, max_age=_TERMINAL_COOKIE_MAX_AGE, samesite="Lax"
        )
    return resp


@bp.route("/add", methods=["POST"])
@login_required
@permission_required("sale.ring")
def add():
    code = (request.form.get("code") or "").strip()
    product_id = request.form.get("product_id")

    resolved = None
    if product_id:
        product = db.session.get(Product, int(product_id))
        if product is not None:
            resolved = (product, product.sell_price_paisa, None)
    elif code:
        resolved = _resolve(code)

    if resolved is None:
        # ADR-0047 §2: nothing is created at the till. Several matches -> pick one; a barcode
        # waiting in an import for its price -> an Admin may price it here (ADR-0050); none ->
        # say so (an Admin adds new products in Stock).
        if code and inv.list_products(query=code, limit=2)[1] > 1:
            return redirect(url_for("till.index", pick=code))
        parked = imp.find_parked_row(code) if code else None
        if parked is not None:
            return redirect(url_for("till.index", price=parked.id))
        flash(f"Nothing in the catalogue matches “{code}”." if code
              else "Scan an item or type its name.", "error")
        return redirect(url_for("till.index"))

    product, unit_price, barcode_id = resolved
    if not _has_room(product):
        return redirect(url_for("till.index"))
    _add_to_cart(product, unit_price, barcode_id)
    return redirect(url_for("till.index"))


def _has_room(product: Product) -> bool:
    """Room for one more of ``product``; refuses by name (flash) when there isn't."""
    room = _room_milli(_cart(), product)
    # a sealed pack needs a whole unit of room; a loose item just needs some left
    if room is not None and (room <= 0 or (not product.allows_fractional and room < 1000)):
        _refuse_no_room(product)
        return False
    return True


@bp.route("/price", methods=["POST"])
@login_required
@permission_required("sale.ring")
def price_parked():
    """An Admin at the counter prices an import row that was waiting for its price; it becomes
    a product with its barcode and goes in the cart (ADR-0050). The approver's own name and
    password, as for a credit-limit override (ADR-0014); wrong passwords count to lockout."""
    row = db.session.get(CatalogImportRow, request.form.get("row_id", type=int) or 0)
    if row is None or row.status != "needs_price":
        flash("That item has already been priced — scan it again.", "error")
        return redirect(url_for("till.index"))
    back = url_for("till.index", price=row.id)
    sell = _rupees_to_paisa(request.form.get("sell_price"))
    cost = _rupees_to_paisa(request.form.get("cost_price"))
    if not sell or sell <= 0:
        flash("Enter a selling price above Rs 0.", "error")
        return redirect(back)
    approver = (request.form.get("approver") or "").strip()
    if not approver:
        flash("An Admin's name and password are needed to price it.", "error")
        return redirect(back)
    try:
        admin = auth_service.authenticate(
            approver, request.form.get("approver_password", ""), datetime.now(UTC),
            max_attempts=current_app.config["LOGIN_MAX_ATTEMPTS"],
            lockout_minutes=current_app.config["LOGIN_LOCKOUT_MINUTES"],
        )
    except auth_service.AuthError:
        db.session.commit()  # keep the failed-attempt count
        flash("That Admin name or password didn't match.", "error")
        return redirect(back)
    if not (role_has_permission(admin.role, "catalog.manage")
            and role_has_permission(admin.role, "product.edit_price")):
        flash("Only an Admin can price an item.", "error")
        return redirect(back)
    try:
        product = imp.price_parked_row(row, sell_price_paisa=sell, cost_price_paisa=cost,
                                       approved_by_user_id=admin.id)
    except inv.InventoryError as exc:
        flash(str(exc), "error")
        return redirect(back)
    match = inv.resolve_barcode(row.barcode) if row.barcode else None
    if match is not None and match.product.id != product.id:
        match = None  # the code was already on another product, so it wasn't attached here
    if _has_room(product):
        _add_to_cart(product, product.sell_price_paisa,
                     match.product_barcode.id if match is not None else None)
    flash(f"{product.name} priced at {money.format_rupees(product.sell_price_paisa)}, "
          f"approved by {admin.name}.", "info")
    return redirect(url_for("till.index"))


def _add_to_cart(product: Product, unit_price: int, barcode_id: int | None) -> None:
    cart = _cart()
    if not product.allows_fractional:
        # sealed pack: one row per product, bump the stepper if already there
        for row in cart:
            if row["product_id"] == product.id and row["quantity_source"] == "stepper":
                row["quantity_milli"] += 1000
                _save(cart)
                return
    cart.append(
        {
            "product_id": product.id,
            "name": product.name,
            "unit_label": product.unit_label,
            "unit_price_paisa": unit_price,
            "allows_fractional": product.allows_fractional,
            # sealed -> a stepper of 1; loose -> waiting for a weight (ADR-0005)
            "quantity_milli": None if product.allows_fractional else 1000,
            "quantity_source": "manual_weight" if product.allows_fractional else "stepper",
            "typed_amount_paisa": None,
            "product_barcode_id": barcode_id,
        }
    )
    _save(cart)


def _over_room(cart: list[dict], index: int, row: dict, milli: int) -> bool:
    """Refuse a weight/amount that would take the cart past the stock level,
    saying what's left. True means refused (the flash is already set)."""
    product = db.session.get(Product, row["product_id"])
    if product is None:
        return False
    room = _room_milli(cart, product, exclude=index)
    if room is None or milli <= room:
        return False
    if room <= 0:
        _refuse_no_room(product)
    else:
        flash(
            f"Only {_fmt_qty(room, product.unit_label)} of {product.name} left to sell.",
            "error",
        )
    return True


@bp.route("/line/<int:index>", methods=["POST"])
@login_required
@permission_required("sale.ring")
def update_line(index: int):
    cart = _cart()
    if not 0 <= index < len(cart):
        abort(404)
    row = cart[index]
    op = request.form.get("op")

    if op == "remove":
        cart.pop(index)
        _save(cart)
        return redirect(url_for("till.index"))

    if op in {"inc", "dec"}:
        if row["quantity_source"] != "stepper":
            abort(400)
        if op == "inc":
            product = db.session.get(Product, row["product_id"])
            room = _room_milli(cart, product) if product is not None else None
            if room is not None and room < 1000:
                _refuse_no_room(product)
                return redirect(url_for("till.index"))
        row["quantity_milli"] += 1000 if op == "inc" else -1000
        if row["quantity_milli"] <= 0:
            cart.pop(index)
        _save(cart)
        return redirect(url_for("till.index"))

    if op == "set_weight":
        milli = _weight_to_milli(request.form.get("weight"))
        if not milli or milli <= 0:
            flash("Enter a weight.", "error")
            return redirect(url_for("till.index"))
        if _over_room(cart, index, row, milli):
            return redirect(url_for("till.index"))
        row["quantity_source"] = "manual_weight"
        row["quantity_milli"] = milli
        row["typed_amount_paisa"] = None
        _save(cart)
        return redirect(url_for("till.index"))

    if op == "set_amount":
        amount = _rupees_to_paisa(request.form.get("amount"))
        if not amount or amount <= 0:
            flash("Enter an amount in whole rupees.", "error")
            return redirect(url_for("till.index"))
        try:
            milli = pricing.compute_quantity_from_amount(
                amount, row["unit_price_paisa"]
            )
        except ValueError:
            flash("That item has no price to work from.", "error")
            return redirect(url_for("till.index"))
        if _over_room(cart, index, row, milli):
            return redirect(url_for("till.index"))
        row["quantity_source"] = "manual_amount"
        row["typed_amount_paisa"] = amount
        row["quantity_milli"] = milli
        _save(cart)
        return redirect(url_for("till.index"))

    abort(400)


@bp.route("/customers")
@login_required
@permission_required("khata.view")
def customer_search():
    """The Khata picker's results — a fragment, fetched as the cashier types."""
    q = (request.args.get("q") or "").strip()
    customers = khata_service.search_for_till(q) if q else []
    return render_template("till/_customer_results.html", customers=customers, q=q)


@bp.route("/customer", methods=["POST"])
@login_required
@permission_required("sale.take_payment")
def choose_customer():
    if request.form.get("op") == "clear":
        session.pop(_CUSTOMER_KEY, None)
        return redirect(url_for("till.index"))
    customer = db.session.get(Customer, request.form.get("customer_id", type=int) or 0)
    if customer is None or not customer.is_active:
        flash("That Khata could not be found.", "error")
    else:
        session[_CUSTOMER_KEY] = customer.id
    return redirect(url_for("till.index"))


@bp.route("/clear", methods=["POST"])
@login_required
@permission_required("sale.ring")
def clear():
    session.pop(_CART_KEY, None)
    session.pop(_CUSTOMER_KEY, None)  # a cleared cart is a new customer
    return redirect(url_for("till.index"))


# --- checkout ---------------------------------------------------------


@bp.route("/checkout", methods=["POST"])
@login_required
@permission_required("sale.take_payment")
def checkout():
    lines: list[CartLine] = []
    for row in _cart():
        line = _to_cartline(row)
        if line is None:
            flash("An item left the catalogue. Check the cart and try again.", "error")
            return redirect(url_for("till.index"))
        lines.append(line)

    summary = sales_service.summarize_cart(lines)
    if not lines:
        flash("The cart is empty.", "error")
        return redirect(url_for("till.index"))
    if not summary.ready:
        flash("Every loose item still needs a weight.", "error")
        return redirect(url_for("till.index"))

    payment_method = request.form.get("payment_method", "")
    tendered = _rupees_to_paisa(request.form.get("amount_tendered"))
    customer = _till_customer() if payment_method == "credit" else None
    if payment_method == "credit" and customer is None:
        flash("Choose whose Khata this goes on.", "error")
        return redirect(url_for("till.index"))

    # ADR-0014 / ADR-0026 §6: an Admin at the counter approves an over-limit sale
    # with their own name and password; wrong passwords count toward lockout.
    override_by = None
    approver = (request.form.get("approver") or "").strip()
    if customer is not None and approver:
        try:
            admin = auth_service.authenticate(
                approver, request.form.get("approver_password", ""), datetime.now(UTC),
                max_attempts=current_app.config["LOGIN_MAX_ATTEMPTS"],
                lockout_minutes=current_app.config["LOGIN_LOCKOUT_MINUTES"],
            )
        except auth_service.AuthError:
            db.session.commit()  # keep the failed-attempt count
            flash("That Admin name or password didn't match.", "error")
            return redirect(url_for("till.index"))
        if not role_has_permission(admin.role, "khata.override_limit"):
            flash("Only an Admin can approve going over a credit limit.", "error")
            return redirect(url_for("till.index"))
        override_by = admin.id

    try:
        sale = sales_service.record_sale(
            lines=lines,
            payment_method=payment_method,
            user_id=current_user.id,
            customer_id=customer.id if customer else None,
            override_authorised_by_user_id=override_by,
            amount_tendered_paisa=tendered,
            terminal_label=_terminal_label(),
        )
    except (sales_service.SaleError, inv.InventoryError, khata_service.KhataError) as exc:
        flash(str(exc), "error")
        return redirect(url_for("till.index"))

    session.pop(_CART_KEY, None)
    session.pop(_CUSTOMER_KEY, None)
    # The sale is committed; the receipt is a secondary action that must not
    # raise into this request (ADR-0003 §6). A dead printer -> PDF offered.
    outcome = receipts.issue_receipt(sale)
    return redirect(
        url_for("till.complete", sale_id=sale.id, receipt=outcome.medium)
    )


@bp.route("/complete/<int:sale_id>")
@login_required
@permission_required("sale.ring")
def complete(sale_id: int):
    sale = db.session.get(Sale, sale_id) or abort(404)
    items = list(sale.items)
    return render_template(
        "till/complete.html",
        sale=sale,
        items=items,
        receipt_medium=request.args.get("receipt"),
    )


@bp.route("/receipt/<int:sale_id>.pdf")
@login_required
@permission_required("sale.ring")
def receipt_pdf(sale_id: int):
    sale = db.session.get(Sale, sale_id) or abort(404)
    # as_attachment: the desktop window has no address bar and no Back button, so a PDF opened
    # in place is a dead end — the only way out was closing Sukoon (found on the VM, 2026-09-18).
    # Downloaded, it appears in the window's download bar and opens in the PC's own PDF viewer.
    return send_file(
        io.BytesIO(receipts.receipt_pdf(sale)),
        mimetype="application/pdf",
        as_attachment=True,
        download_name=f"{sale.invoice_number}.pdf",
    )


@bp.route("/receipt/<int:sale_id>/reprint", methods=["POST"])
@login_required
@permission_required("sale.ring")
def reprint_receipt(sale_id: int):
    sale = db.session.get(Sale, sale_id) or abort(404)
    outcome = receipts.issue_receipt(sale)
    if outcome.printed:
        flash("Receipt sent to the printer.", "info")
    else:
        flash("Printer unavailable — use the PDF.", "error")
    return redirect(
        url_for("till.complete", sale_id=sale.id, receipt=outcome.medium)
    )
