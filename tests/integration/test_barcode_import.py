"""Barcodes in the product import (ADR-0048), and pricing a parked row at the till (ADR-0050),
end to end. Sample data only: the client's own file never enters this repository."""
from __future__ import annotations

import io
import os
from pathlib import Path

import pytest

from sukoon.extensions import db
from sukoon.models import CatalogImportRow, Product, ProductBarcode, StockMovement
from sukoon.seed import seed_invoice_counter
from sukoon.services import catalog_import_service as imp
from sukoon.services import inventory_service as inv
from sukoon.services.money import rupees_input_value
from tests.conftest import ADMIN_PASSWORD, CASHIER_PASSWORD

HEADER = ("Barcode,Name,Category,Cost Price,Selling Price,Low Stock Level,"
          "Barcode Source,Price Source\n")
# Made-up names and figures; only the barcodes are real (public maker codes and the GS1 in-store
# range), because the UPC-A/EAN-13 and leading-zero cases need real shapes.
FILE = HEADER + """42631637,Amla Preserve 500g,Pickles,100,150,1,original,shop
017273502551,Mustard Paste 227g,Sauces,120,180,1,original,shop
788821150189,Biryani Masala 60g,Masala,40.25,60,1,matched,shop
2000000000015,Sugar 1/2 Kg,Sugar,20,25,10,shop-code,shop
8961014021585,Tomato Ketchup 500 g,Sauces,,,1,catalog,
8961003523496,Tuc 30 Ticky Packs,Biscuits,,90,1,catalog,ary
"""


def _import(staff, text=FILE):
    return imp.create_import(filename="pack.csv", data=text.encode("utf-8-sig"),
                             user_id=staff["admin"].id)


def _product(name):
    return db.session.scalar(db.select(Product).where(Product.name == name))


def _codes(product):
    return sorted(b.barcode for b in product.barcodes if b.is_active)


def _row(batch, name):
    return next(r for r in batch.rows if r.name == name)


# --- reading the column (§1) ---------------------------------------------------------------

def test_every_row_becomes_a_product_with_exactly_its_barcode(seeded):
    batch = _import(seeded)
    assert imp.add_ready_to_stock(batch, user_id=seeded["admin"].id) == 5
    assert _codes(_product("Amla Preserve 500g")) == ["42631637"]
    assert _codes(_product("Mustard Paste 227g")) == ["017273502551"]  # its 0 kept
    assert _codes(_product("Biryani Masala 60g")) == ["788821150189"]
    assert _codes(_product("Sugar 1/2 Kg")) == ["2000000000015"]
    assert _codes(_product("Tuc 30 Ticky Packs")) == ["8961003523496"]
    assert db.session.query(ProductBarcode).count() == 5
    assert inv.resolve_barcode("017273502551").product.name == "Mustard Paste 227g"


def test_a_row_without_a_price_stays_parked_with_its_barcode(seeded):
    batch = _import(seeded)
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    ketchup = _row(batch, "Tomato Ketchup 500 g")
    assert ketchup.status == "needs_price" and ketchup.barcode == "8961014021585"
    assert _product("Tomato Ketchup 500 g") is None
    assert inv.resolve_barcode("8961014021585") is None


def test_a_file_without_a_barcode_column_imports_as_before(seeded):
    batch = _import(seeded, "Name,Selling Price\nPlain Biscuit,50\n")
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert _product("Plain Biscuit").barcodes == []


def test_a_damaged_barcode_is_not_stored_and_is_listed(seeded):
    batch = _import(seeded, HEADER + "8.96E+12,Excel Victim,Food,,100,1,original,shop\n")
    row = batch.rows[0]
    assert row.barcode is None and "damaged" in row.barcode_note and "8.96E+12" in row.barcode_note
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert _product("Excel Victim").barcodes == []  # the product still comes in
    assert [r.name for r in imp.rows_barcode_not_attached(batch)] == ["Excel Victim"]


# --- never lost silently (§2) ---------------------------------------------------------------

def test_a_barcode_already_on_a_product_is_listed_not_moved(seeded):
    old = inv.create_product(name="Shelf Item", sell_price_paisa=100)
    inv.assign_barcode(product=old, code="42631637", user_id=seeded["admin"].id)
    batch = _import(seeded)
    amla = _row(batch, "Amla Preserve 500g")
    assert amla.barcode is None and amla.barcode_note == "Barcode 42631637 already on Shelf Item"
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert _product("Amla Preserve 500g").barcodes == []
    assert inv.resolve_barcode("42631637").product.id == old.id


def test_a_barcode_scanned_on_between_upload_and_add_is_caught(seeded):
    batch = _import(seeded)
    elsewhere = inv.create_product(name="Scanned In Meanwhile", sell_price_paisa=100)
    inv.assign_barcode(product=elsewhere, code="42631637", user_id=seeded["admin"].id)
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert _product("Amla Preserve 500g").barcodes == []
    assert "already on Scanned In Meanwhile" in _row(batch, "Amla Preserve 500g").barcode_note


def test_a_barcode_on_two_lines_stays_with_the_first(seeded):
    batch = _import(seeded, HEADER + "42631637,First Line,Food,,100,1,original,shop\n"
                                     "42631637,Second Line,Food,,120,1,original,shop\n")
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert _codes(_product("First Line")) == ["42631637"]
    assert _product("Second Line").barcodes == []
    assert _row(batch, "Second Line").barcode_note == (
        "Barcode 42631637 also on line 2 — not attached")


def test_the_review_screen_lists_barcodes_not_attached(client, login, seeded):
    login("OW", ADMIN_PASSWORD)
    client.post("/stock/import/", content_type="multipart/form-data", data={"file": (
        io.BytesIO((HEADER + "8.96E+12,Excel Victim,Food,,100,1,original,shop\n").encode()),
        "pack.csv")})
    page = client.get("/stock/import/1").get_data(as_text=True)
    assert "Barcodes not attached" in page and "Excel Victim" in page


# --- same-name rows (§3, spec 4b) -------------------------------------------------------------

def test_identical_copies_give_their_barcodes_to_the_kept_product(seeded):
    batch = _import(seeded, HEADER + "42631637,Copy Item,Food,10,20,1,original,shop\n"
                                     "2000000000015,Copy Item,Food,10,20,1,shop-code,shop\n")
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert _codes(_product("Copy Item")) == ["2000000000015", "42631637"]


def test_unkept_rows_of_a_chosen_group_give_their_barcodes_to_the_kept_one(seeded):
    batch = _import(seeded, HEADER + "42631637,Ghee 1kg,Ghee,900,1000,1,original,shop\n"
                                     "2000000000015,ghee 1KG,Ghee,950,1050,1,shop-code,shop\n")
    kept = _row(batch, "ghee 1KG")
    imp.choose_from_group(batch, "ghee 1kg", {kept.id})
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert _codes(_product("ghee 1KG")) == ["2000000000015", "42631637"]
    assert _product("Ghee 1kg") is None


def test_keeping_two_rows_of_a_group_attaches_no_unkept_barcode(seeded):
    batch = _import(seeded, HEADER + "42631637,Ghee 1kg,Ghee,900,1000,1,original,shop\n"
                                     "2000000000015,ghee 1KG,Ghee,950,1050,1,shop-code,shop\n"
                                     "2000000000022,GHEE 1kg,Ghee,999,1100,1,shop-code,shop\n")
    a, b = _row(batch, "Ghee 1kg"), _row(batch, "ghee 1KG")
    imp.choose_from_group(batch, "ghee 1kg", {a.id, b.id})
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert _codes(_product("Ghee 1kg")) == ["42631637"]
    assert _codes(_product("ghee 1KG")) == ["2000000000015"]
    third = _row(batch, "GHEE 1kg")
    assert "kept more than one" in third.barcode_note
    assert third in imp.rows_barcode_not_attached(batch)


# --- found online: flagged until checked (§4) -----------------------------------------------

@pytest.fixture
def admin(client, login, seeded):
    login("OW", ADMIN_PASSWORD)
    return seeded


def _upload(client, text=FILE):
    client.post("/stock/import/", content_type="multipart/form-data",
                data={"file": (io.BytesIO(text.encode("utf-8-sig")), "pack.csv")})
    client.post("/stock/import/1/add")


def _save(client, p, **over):
    form = {"name": p.name, "category_id": str(p.category_id or ""),
            "cost_price": rupees_input_value(p.cost_price_paisa),
            "sell_price": rupees_input_value(p.sell_price_paisa),
            "low_stock_threshold": str((p.low_stock_threshold_milli or 0) // 1000),
            "barcode": ""}
    form.update(over)
    return client.post(f"/stock/import/1/products/{p.id}?show=check_barcode", data=form,
                       follow_redirects=True)


def test_a_matched_barcode_is_listed_for_checking(client, admin):
    _upload(client)
    batch = imp.get_import(1)
    assert _row(batch, "Biryani Masala 60g").barcode_unverified
    assert not _row(batch, "Amla Preserve 500g").barcode_unverified  # original
    assert imp.compute_worklist_counts(batch)["check_barcode"] == 1
    page = client.get("/stock/import/1/products?show=check_barcode").get_data(as_text=True)
    assert "Biryani Masala 60g" in page and "was found online" in page


def test_scanning_the_same_pack_confirms_it(client, admin):
    _upload(client)
    masala = _product("Biryani Masala 60g")
    _save(client, masala, barcode="0788821150189")  # the scanner's EAN-13 form of it
    assert imp.compute_worklist_counts(imp.get_import(1))["check_barcode"] == 0
    assert _codes(masala) == ["788821150189"]  # nothing added, nothing removed


def test_scanning_a_different_pack_replaces_the_online_barcode(client, admin):
    _upload(client)
    masala = _product("Biryani Masala 60g")
    page = _save(client, masala, barcode="788821150196").get_data(as_text=True)
    assert "barcode 788821150196 attached" in page
    assert "The barcode found online (788821150189) was switched off" in page  # said, not silent
    db.session.expire_all()
    assert _codes(masala) == ["788821150196"]
    assert inv.resolve_barcode("788821150189") is None  # the wrong one no longer rings it up
    assert imp.compute_worklist_counts(imp.get_import(1))["check_barcode"] == 0


# --- undo (§5) ---------------------------------------------------------------------------------

def test_undo_deletes_unused_products_barcodes_and_deactivates_used_ones(seeded):
    batch = _import(seeded)
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    sugar = _product("Sugar 1/2 Kg")
    inv.apply_stock_movement(product=sugar, movement_type="correction", quantity_milli=5_000,
                             reason="count", user_id=seeded["admin"].id)
    deleted, deactivated = imp.undo_import(batch)
    assert (deleted, deactivated) == (4, 1)
    assert db.session.query(ProductBarcode).filter_by(is_active=True).count() == 0
    assert inv.resolve_barcode("2000000000015") is None  # used: kept, but inactive
    assert db.session.query(ProductBarcode).count() == 1
    assert _row(batch, "Amla Preserve 500g").barcode_product_id is None  # waits again
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)  # and can come back
    assert _codes(_product("Amla Preserve 500g")) == ["42631637"]


# --- UPC-A and EAN-13 (§6) -------------------------------------------------------------------

def test_upc_a_and_its_ean_13_form_are_one_barcode(seeded):
    batch = _import(seeded)
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    masala = _product("Biryani Masala 60g")
    assert inv.resolve_barcode("0788821150189").product.id == masala.id
    other = inv.create_product(name="Other", sell_price_paisa=100)
    with pytest.raises(inv.DuplicateBarcodeError):
        inv.assign_barcode(product=other, code="0788821150189", user_id=seeded["admin"].id)


def test_a_twin_in_the_file_counts_as_the_same_barcode(seeded):
    batch = _import(seeded, HEADER + "788821150189,Twelve,Food,,100,1,matched,shop\n"
                                     "0788821150189,Thirteen,Food,,100,1,matched,shop\n")
    assert _row(batch, "Thirteen").barcode is None
    assert "also on line 2" in _row(batch, "Thirteen").barcode_note


# --- a parked row priced at the till (ADR-0050) ------------------------------------------------

@pytest.fixture
def parked(seeded):
    seed_invoice_counter()
    batch = _import(seeded)
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    return _row(batch, "Tomato Ketchup 500 g")


@pytest.fixture
def till(client, login, parked):
    login("T1", CASHIER_PASSWORD)
    return client


def _price(client, row, **over):
    form = {"row_id": str(row.id), "sell_price": "180", "cost_price": "",
            "approver": "OW", "approver_password": ADMIN_PASSWORD}
    form.update(over)
    return client.post("/till/price", data=form, follow_redirects=True)


def _cart(client):
    with client.session_transaction() as s:
        return [(r["name"], r["quantity_milli"]) for r in s.get("cart", [])]


def test_scanning_a_parked_barcode_asks_for_its_price(till, parked):
    page = till.post("/till/add", data={"code": "8961014021585"},
                     follow_redirects=True).get_data(as_text=True)
    assert "Tomato Ketchup 500 g isn&#39;t priced yet." in page or \
        "Tomato Ketchup 500 g isn't priced yet." in page
    assert _cart(till) == [] and _product("Tomato Ketchup 500 g") is None


def test_an_admin_prices_it_and_it_sells(till, parked):
    page = _price(till, parked, cost_price="150").get_data(as_text=True)
    assert "approved by Owner" in page
    ketchup = _product("Tomato Ketchup 500 g")
    assert (ketchup.sell_price_paisa, ketchup.cost_price_paisa) == (18_000, 15_000)
    assert _codes(ketchup) == ["8961014021585"]
    db.session.refresh(parked)
    assert parked.status == "imported" and parked.product_id == ketchup.id
    assert _cart(till) == [("Tomato Ketchup 500 g", 1_000)]
    till.post("/till/add", data={"code": "8961014021585"})  # the next scan is a plain sale
    assert _cart(till) == [("Tomato Ketchup 500 g", 2_000)]
    resp = till.post("/till/checkout", data={"payment_method": "cash", "amount_tendered": "400"},
                     follow_redirects=True)
    assert b"Sale complete" in resp.data  # never counted, so it sells (ADR-0049)
    found = db.session.query(StockMovement).filter_by(
        product_id=ketchup.id, reference_type=inv.FOUND_AT_TILL).count()
    assert found == 1


def test_the_product_is_created_by_the_approver(till, parked, seeded):
    _price(till, parked)
    assert _product("Tomato Ketchup 500 g").created_by_user_id == seeded["admin"].id


def test_a_wrong_password_creates_nothing_and_counts_toward_lockout(till, parked, seeded):
    page = _price(till, parked, approver_password="wrong").get_data(as_text=True)
    assert "didn&#39;t match" in page or "didn't match" in page
    assert _product("Tomato Ketchup 500 g") is None and _cart(till) == []
    db.session.refresh(seeded["admin"])
    assert seeded["admin"].failed_login_attempts == 1


def test_a_cashier_cannot_approve_a_price(till, parked):
    page = _price(till, parked, approver="T1",
                  approver_password=CASHIER_PASSWORD).get_data(as_text=True)
    assert "Only an Admin can price an item." in page
    assert _product("Tomato Ketchup 500 g") is None


@pytest.mark.parametrize("price", ["", "0"])
def test_no_price_is_refused(till, parked, price):
    page = _price(till, parked, sell_price=price).get_data(as_text=True)
    assert "Enter a selling price above Rs 0." in page
    assert _product("Tomato Ketchup 500 g") is None


def test_the_twin_of_a_parked_barcode_finds_it(seeded):
    batch = _import(seeded, HEADER + "788821150189,Unpriced UPC,Food,,,1,catalog,\n")
    assert imp.find_parked_row("0788821150189").id == batch.rows[0].id


def test_a_code_matching_nothing_offers_nothing_to_create(till, parked):
    page = till.post("/till/add", data={"code": "5000000000000"},
                     follow_redirects=True).get_data(as_text=True)
    assert "Nothing in the catalogue matches" in page and "priced yet" not in page


def test_a_typed_name_never_reaches_a_parked_row(till, parked):
    page = till.post("/till/add", data={"code": "Tomato Ketchup"},
                     follow_redirects=True).get_data(as_text=True)
    assert "priced yet" not in page


def test_the_needs_a_price_list_finds_a_row_by_barcode(client, admin, parked):
    page = client.get("/stock/import/1?price_q=8961014021585").get_data(as_text=True)
    assert "Tomato Ketchup 500 g" in page
    page = client.get("/stock/import/1?price_q=0000000000000").get_data(as_text=True)
    assert "No row waiting for a price matches" in page


# --- the real file, when it is on this machine ---------------------------------------------

_REAL = os.environ.get("SUKOON_BARCODE_PACK")


@pytest.mark.skipif(not _REAL, reason="set SUKOON_BARCODE_PACK to the client's CSV to run")
def test_the_client_file_imports_in_one_go(seeded):
    """Spec D: the whole file (~11,700 rows) in one transaction. The file stays off the repo;
    this runs only on a machine that has it."""
    batch = imp.create_import(filename="pack.csv", data=Path(_REAL).read_bytes(),
                              user_id=seeded["admin"].id)
    added = imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert added == imp.compute_summary(batch)["imported"] > 10_000
    # every imported row that kept its barcode has it on its own product
    stray = db.session.scalar(db.select(db.func.count()).select_from(CatalogImportRow).where(
        CatalogImportRow.status == "imported", CatalogImportRow.barcode.is_not(None),
        CatalogImportRow.barcode_note.is_(None),
        CatalogImportRow.barcode_product_id.is_distinct_from(CatalogImportRow.product_id)))
    assert stray == 0


# --- labels for shop codes (spec §C) -------------------------------------------------------

def test_shop_code_labels_are_listed_by_category_and_print(client, admin):
    _upload(client)
    batch = imp.get_import(1)
    counts = imp.compute_shop_code_label_counts(batch)
    assert [(name, n) for _, name, n in counts] == [("Sugar", 1)]  # only the 200… code
    page = client.get("/stock/import/1/labels").get_data(as_text=True)
    assert "Sugar" in page and "Print 1" in page
    cid = counts[0][0]
    resp = client.post("/stock/import/1/labels.pdf", data={"category_id": str(cid), "start": "0"})
    assert resp.status_code == 200 and resp.data.startswith(b"%PDF")


def test_a_cashier_cannot_print_shop_code_labels(client, login, seeded):
    login("T1", CASHIER_PASSWORD)
    assert client.get("/stock/import/1/labels").status_code == 403


# --- review fixes, 2026-12-16 --------------------------------------------------------------

def test_a_same_name_copy_with_the_same_barcode_is_not_listed_as_lost(seeded):
    batch = _import(seeded, HEADER + "42631637,Copy Item,Food,10,20,1,original,shop\n"
                                     "42631637,Copy Item,Food,10,20,1,original,shop\n")
    imp.add_ready_to_stock(batch, user_id=seeded["admin"].id)
    assert _codes(_product("Copy Item")) == ["42631637"]
    assert imp.rows_barcode_not_attached(batch) == []
    assert imp.compute_summary(batch)["barcodes_not_attached"] == 0


def test_confirming_one_online_barcode_leaves_the_others_to_check(client, admin):
    _upload(client, HEADER + "8964000176955,Twin Online,Food,10,20,1,matched,shop\n"
                             "6261149033166,Twin Online,Food,10,20,1,matched,shop\n")
    product = _product("Twin Online")
    assert sorted(imp.barcodes_to_check(product)) == ["6261149033166", "8964000176955"]
    page = _save(client, product, barcode="8964000176955").get_data(as_text=True)
    assert "Barcode found online confirmed." in page
    assert imp.barcodes_to_check(product) == ["6261149033166"]  # not scanned: still flagged
    assert imp.compute_worklist_counts(imp.get_import(1))["check_barcode"] == 1


def test_a_priced_row_whose_barcode_is_taken_is_not_sold_against_the_other_product(till, parked,
                                                                                     seeded):
    other = inv.create_product(name="Other Ketchup", sell_price_paisa=100)
    taken = inv.assign_barcode(product=other, code="8961014021585", user_id=seeded["admin"].id)
    _price(till, parked)
    ketchup = _product("Tomato Ketchup 500 g")
    assert ketchup is not None and ketchup.barcodes == []  # listed, not attached
    with till.session_transaction() as s:
        line = s["cart"][0]
    assert line["product_id"] == ketchup.id and line["product_barcode_id"] != taken.id
    assert line["product_barcode_id"] is None


def test_a_long_name_never_pushes_the_price_off_a_label():
    from sukoon.routes.catalog_import import _CAPTION_MAX, _label_caption
    caption = _label_caption("Shan Biryani Masala Double Pack Special Edition 100g", 25_000)
    assert caption.endswith("Rs 250") and len(caption) <= _CAPTION_MAX
    assert _label_caption("Sugar 1/2 Kg", 3_000) == "Sugar 1/2 Kg  •  Rs 30"
