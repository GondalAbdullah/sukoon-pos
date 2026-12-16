# 0048 — Barcodes in the Product Import

Status: **Accepted** 2026-12-15 — chosen by the developer
Date: 2026-12-15
Phase: post-release (1.2.1)
Amends: [ADR-0043](0043-product-spreadsheet-import.md) §1 ("no barcode column"), §2 (review screen), §5 (undo)
Depends on: [ADR-0009](0009-multiple-barcodes-per-product.md), [ADR-0018](0018-product-identity-codes.md)
Related: GitHub issue #1 (Haseeb Ahsan's barcode pack, version 2)

## Context

ADR-0043 imported the shop's product list without barcodes: Excel had turned 6,731 of them
into scientific notation, and "a wrong barcode is worse than none: it rings up the wrong
product". The shop was to scan barcodes on, shelf by shelf, on the worklist.

Haseeb Ahsan, who works with the client, has rebuilt the list with a `Barcode` column
(`docs/import` format plus `Barcode`, `Barcode Source`, `Price Source`). Measured on version 2
(11,675 rows), on 2026-12-15:

- Every code has a valid GS1 check digit; no code repeats, even ignoring leading zeros.
- Of 7,950 shop items: **158** barcodes survived Excel (`original`), **401** were found in
  public catalogues and matched by brand, words and pack size (`matched`), and **7,391** are new
  EAN-13 shop codes starting `200` (`shop-code`), for labels.
- 3,725 extra `catalog` products the shop doesn't list yet, with real codes.
- 258 codes start with `0`; some are 12-digit UPC-A codes that a scanner may send with a
  thirteenth, leading `0`.
- At least one `matched` code is wrong: `9789695098097` on *Paradontax Herbal 50gm* is a book
  ISBN. ADR-0043's concern is real for the online matches.

## Decision

### 1. The import reads an optional `Barcode` column, as text

- Header case and spacing don't matter, as for the other columns. Files without it import as
  before.
- The cell is kept **as written** (spaces trimmed): `017273502551` keeps its `0`. It is never
  read as a number.
- A cell that is not a plain code — Excel's scientific notation (`8.96E+12`), a decimal point,
  anything but letters, digits and `-`, or longer than 32 characters — is **not stored**. The row
  still imports, without a barcode, and the review screen lists it as "barcode damaged in the
  file".
- `Price Source` is ignored. `Barcode Source` is read for one value only, see §4.

### 2. A barcode is never dropped silently

- **Already on a product** in Sukoon: the row imports, the barcode is not attached, and the
  review screen says "Barcode already on *<product>*". Checked at upload and again at
  "Add to stock" (a barcode may be scanned on in between).
- **On two rows of the file**: the first row keeps it; the later row imports without it, listed
  as "Barcode also on line *N*". Two rows of the **same name** with the same barcode are one
  product repeated, not a clash: the barcode goes on that product and nothing is listed. (The spec's alternative — sending both rows to "choose which to
  keep" — mixes two different reasons into one group screen and was not used.)
- The review screen has a **Barcodes not attached** list with every such row and its reason.

### 3. Barcodes go on in the same transaction as the products

"Add to stock" creates each product's `product_barcode` in the same all-or-nothing
transaction, flushed in bulk — not one commit per barcode.

**Same-name rows (ADR-0043 §2)**: when identical copies are collapsed onto the first row, or the
owner keeps one row of a differing group, the barcodes of the rows not kept go onto the product
that was kept — a shop's repeat items were often the same product under two codes. If the owner
keeps **more than one** row of a group, the unkept rows' barcodes are not attached (there is no
telling which product they belong to) and are listed under §2's list.

### 4. Barcodes found online are attached but flagged until checked on the shelf

A row whose `Barcode Source` is `matched` is attached like any other, and flagged on the import
row. The worklist gains a filter **Check barcode** listing those products. Scanning the real pack
into the row's barcode box settles it:

- the same code (or its UPC-A/EAN-13 twin, §6): confirmed, the flag clears — for that code
  only; a product carrying several online codes (merged same-name rows) keeps the others listed;
- a different code: the online one is deactivated and the scanned one attached, and the
  worklist says so ("The barcode found online (…) was switched off").

`original` and `shop-code` barcodes are not flagged. A `matched` code that is wrong still rings
up its product until someone checks it — accepted by the developer as the price of selling on
day one; the list makes the checking finite.

### 5. Undo removes the barcodes

ADR-0043 §5's undo already deletes the barcodes of products it deletes. Products it only
deactivates (they have history) now have their barcodes deactivated too, so a scan finds nothing
rather than an inactive product.

### 6. UPC-A and EAN-13 are the same code

A 12-digit numeric code and the same code with one leading `0` (13 digits) are one barcode.
Barcodes are **stored as written**; the till's lookup, and every "already assigned" check, also
try the twin (one leading `0` added to a 12-digit code, or removed from a 13-digit one starting
`0`). Nothing else is normalised — EAN-8, shop codes and `SK-` codes match exactly.

## Alternatives Considered

- **Keep ADR-0043 §1, no barcodes in the import** — rejected: the client would scan 7,950
  barcodes on by hand, the friction Haseeb's pack removes.
- **Import `matched` codes as-is, unflagged** — rejected: at least one is known wrong, and
  nothing would ever prompt a check.
- **Hold `matched` codes back until the client's shelf check** — rejected by the developer: 401
  of the shop's own items would not scan on import day.
- **Normalise every 12-digit code to 13 digits on save** — rejected: rewrites barcodes already in
  live databases and on printed labels; trying the twin on lookup changes nothing stored.
- **A unique index on the normalised form** — not now: needs a migration of `product_barcode`
  and a decision about existing twins. Every write path checks the twin instead.

## Consequences

**Easier:** an import of Haseeb's file makes ~8,000 scannable products in one step; the worklist's
"no barcode yet" list is nearly empty.

**Harder:** `catalog_import_row` gains three columns (migration). A wrong online match sells the
wrong item until someone works through **Check barcode**.

## Consequential test cases

- `Barcode`/`BARCODE `/` barcode` all read; a file without the column imports as before
- `017273502551` is stored with its leading `0`; `8.96E+12` is not stored and is listed as damaged
- 20-row file → 20 products, each with exactly its barcode
- A barcode already on a product, and one repeated in the file: the rows import, the barcodes are
  listed with their reason, nothing is lost silently
- Collapsed identical copies and an unkept row of a chosen group give their barcodes to the kept
  product; keeping two rows of a group attaches neither unkept barcode
- A `matched` row is flagged; scanning the same code clears it; scanning another code replaces it
- Undo deletes unused products' barcodes and deactivates used ones'
- `788821150189` and `0788821150189` resolve to the same product, and either form is refused as a
  duplicate of the other
