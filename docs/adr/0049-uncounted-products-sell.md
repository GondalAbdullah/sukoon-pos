# 0049 — A Product Nobody Has Counted Sells

Status: **Accepted** 2026-12-15 — chosen by the developer
Date: 2026-12-15
Phase: post-release (1.2.1)
Supersedes: [ADR-0047](0047-nothing-sells-from-an-empty-shelf.md) §1 ("every product is capped at its stock level, counted or not")
Restores: [ADR-0025](0025-stock-limits-at-the-till.md) §3–§4 (never-counted products uncapped; the shortfall booked "found at the till")
Related: [ADR-0048](0048-barcodes-in-the-product-import.md), [ADR-0050](0050-pricing-a-parked-item-at-the-till.md), GitHub issue #1 (spec §B2)

## Context

ADR-0047 §1 (2026-10-29) capped every product at its stock level: 0 means none. It was chosen
knowing the consequence — the spreadsheet import has no stock figures, so after an import
nothing sells until it is counted — over two softer options (an Admin approves; block counted,
warn on uncounted).

The client's goal, through Haseeb Ahsan (issue #1): **import one file and sell the same day.**
With ADR-0047 §1, every scan of a freshly imported product says "out of stock". The client's
1.2.0 import never got that far (session 39: his re-saved file was refused), so he has not lived
with the rule; it is reversed before it reached his till.

## Decision

**ADR-0025 §1–§5 apply again, unchanged:**

1. A product is **counted** once a person has recorded a `stock_in` (a delivery) or a
   `correction` (a count) for it — derived from the movement history, no column, no migration.
   A "found at the till" booking never makes a product counted.
2. **Counted products are capped** at their stock level at the till, as ADR-0047 and ADR-0025
   both had it.
3. **Never-counted products are not capped.** At checkout, inside the sale's own transaction,
   Sukoon first books exactly the shortfall as a `stock_in` "Found at the till — not yet counted
   (INV-…)", `reference_type = "found_at_till"`, then records the sale; the level ends at zero,
   never below.
4. The till shows a never-counted line as **not counted yet** (text, not colour alone), so the
   cashier knows nothing is limiting it.

ADR-0047 §2 (no products created at the till) stays, except for ADR-0050's one case; ADR-0047 §3
(counting on the import worklist) stays — counting is still how a product becomes capped.

This applies to every never-counted product, not only imported ones: an Admin's hand-added
product with no stock is in exactly the same state (ADR-0025's "bulk-entered twin").

## Alternatives Considered

- **Keep ADR-0047 §1** — rejected: contradicts the client's goal; nothing sells on import day.
- **An Admin approves each uncounted sale** — rejected: on import day *everything* is
  uncounted, so every sale would wait for the owner.
- **An optional `Stock` column in the import, written as an opening count** — not now: nobody
  has the figures, so it would change nothing on import day. Can be added later without
  conflicting with this ADR.
- **A `stock_uncounted` flag on the product (the spec's suggestion)** — rejected: the movement
  history already answers the question; a flag needs a migration and could disagree with it.
- **Only a count (`correction`), not a delivery, ends "uncounted"** — considered: a delivery of 12
  onto a shelf that already holds 8 sets the level to 12, under the real 20, and the till will
  later refuse goods that are there. Not adopted: it keeps ADR-0025's tested rule and the
  Admin's fix (a count on the worklist or in Stock) is one step. Recorded so it is revisited if
  the shop reports false "out of stock" after deliveries.

## Consequences

**Easier:** the shop sells everything from the moment of import.

**Harder:** stock levels, low-stock alerts and stock value say nothing about uncounted products,
the weakness ADR-0047 was written to fix. The **Never counted** section of the stock report is
the shop's to-do list.

## Consequential test cases

- A never-counted product at 0 can be added at the till and sold; checkout books one
  `found_at_till` movement for the shortfall and the level ends at 0
- After that sale it is still never counted, and sells again
- A counted product at 0 is refused, by scan and by name, and checkout refuses an over-stock cart
  (ADR-0047's tests, restricted to counted products)
- A count on the worklist makes the product capped
- The till marks a never-counted line "not counted yet"
