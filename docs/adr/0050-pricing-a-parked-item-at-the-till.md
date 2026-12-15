# 0050 — Pricing a Parked Import Item at the Till

Status: **Accepted** 2026-12-15 — chosen by the developer
Date: 2026-12-15
Phase: post-release (1.2.1)
Supersedes: [ADR-0047](0047-nothing-sells-from-an-empty-shelf.md) §2, for this one case only
Depends on: [ADR-0008](0008-authentication-and-access-control.md) §5, [ADR-0014](0014-credit-limit-enforcement.md), [ADR-0043](0043-product-spreadsheet-import.md), [ADR-0048](0048-barcodes-in-the-product-import.md), [ADR-0049](0049-uncounted-products-sell.md)
Related: GitHub issue #1 (spec §B)

## Context

Haseeb's file has 561 catalogue products with a barcode but no price, and 33 shop items with
no selling price. An import parks them as **Needs a selling price** (ADR-0043 §2): rows, not
products. When a customer brings one to the counter, the barcode finds nothing.

ADR-0047 §2 says the till never creates a product, and ADR-0008 §5 / ADR-0043 §4 say a selling
price is set by someone with the right to set prices, with their password. The client asked
(through Haseeb, spec §B) to price such an item on the spot and sell it.

## Decision

1. **A scan that matches no product** is looked up among parked rows (status *needs a selling
   price*) by barcode, including its UPC-A/EAN-13 twin (ADR-0048 §6). Only a barcode does this;
   typed names still follow ADR-0047 §2.
2. If one is found, the till shows: "***<Name>* isn't priced yet.**" with a small form: the
   **selling price**, an optional **cost price**, and an **Admin's name and password** — the same
   approval the till already uses for going over a credit limit (ADR-0014): the permission is
   checked on the approver, wrong passwords count toward their lockout.
3. The approver needs `catalog.manage` (who may price import rows) **and**
   `product.edit_price` (who may set a selling price). In the shipped roles, an Admin.
4. On approval, in one transaction: the row is priced, becomes a product exactly as "Add to
   stock" makes one (category, SKU, provisional if a Tier C field is empty), its barcode is
   attached, and the row is marked imported. `created_by` is the approver. The product is then
   added to the cart; being never counted, it sells (ADR-0049).
5. Wrong or missing details refuse the whole thing; nothing is created.
6. A code that matches neither a product nor a parked row still says "Nothing in the catalogue
   matches", and offers nothing to create.
7. In **Stock → Import**, the *Needs a selling price* list can be searched by name or barcode,
   so an Admin can price parked rows in bulk, ahead of the counter.

The product belongs to its import batch: undoing the batch deletes it if it was never sold, and
deactivates it otherwise (ADR-0043 §5, ADR-0048 §5).

## Alternatives Considered

- **The cashier types the price; the product is flagged for review** (spec option b) — rejected:
  it removes the password from a selling-price decision, the one control ADR-0043 §4 refused to
  weaken.
- **Not at the till: tell the cashier to ask an Admin to price it in Stock** — rejected by the
  developer: the customer waits while someone opens another screen.
- **A separate PIN for approvals** — rejected: ADR-0008 chose passwords for everyone; the till
  already takes an Admin's name and password.

## Consequences

**Easier:** an unpriced item the customer is holding sells in one step, with the owner's say-so.

**Harder:** a second way products come into existence at the till, narrow but real. It is
limited to rows an Admin already imported, and every one carries its approver.

## Consequential test cases

- Scanning a parked row's barcode shows the price prompt with its name; nothing is created yet
- A correct Admin name and password plus a price creates the product with that barcode and price,
  marks the row imported, and puts it in the cart; the next scan is an ordinary sale
- A wrong password is refused, nothing created, and counts toward lockout
- A cashier's own name and password is refused (lacks the permissions)
- No price, or Rs 0, is refused
- The UPC-A twin of a parked row's barcode finds it
- A code matching nothing offers nothing to create
- The *Needs a selling price* list finds a parked row by barcode
