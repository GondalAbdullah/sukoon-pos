# Sukoon — Project Context

**The single source of truth.** Anyone, human or agent, starting cold should be able
to read this file and be fully oriented in five minutes. Updated at the end of every
work session, not just every phase.

---

## 1. Current phase and status

| | |
|---|---|
| **Phase** | **Phase 6 — Reports & Dashboard — functionally complete** (session 27, [ADR-0034](adr/0034-phase-6-reporting-policy.md); DoD §4m; no gate in the spec). **Phase 7 — Windows Packaging & Offline Installable App — next, opening with a scheduled `grill-with-docs` session.** Phase 5 closed 2026-09-15 (real send under O-23). |
| **Status** | **Session 27:** Phase 6 built — Insights dashboard, five reports (sales, estimated profit, stock value, low stock, outstanding credit) with CSV and PDF exports, Admin only; profit estimated at today's cost prices with coverage stated; every figure checked against a hand-calculated scenario; 10,000-sale performance test. 497 tests. **Session 26:** Phase 5 built against ADR-0027…0033 in three parts — queue/consent/rules, Meta adapter/key store/scheduler, screens — 475 tests, and an end-to-end browser run where the real background worker in `python -m sukoon.run` sent a credit-sale notice by itself (fake provider). Three real bugs found by the tests and fixed (§6). **Session 25:** the Phase 5 `grill-with-docs` session ran on the session-24 proposal — 26 questions, 7 ADRs (0027–0033), O-20 resolved, O-18's trigger sharpened, O-23 opened for Meta facts that must be checked when the account exists. **Session 23:** Phase 4 built — customers with duplicate-number and in-person confirmation (ADR-0013), a single ledger writer that sales, refunds and payments all go through, full/partial/over-payments, credit limits with Admin approval at the till (ADR-0014), overdue flags (ADR-0015), month statements on shop time with an A4 PDF, the Khata screen, and a Khata picker replacing the till's raw customer ID. 363 tests pass; verified in real Chrome. **Session 22:** the client answered O-21/O-22 — shop timezone (ADR-0024) and stock limits at the till (ADR-0025) built; along the way found and fixed a latent bug (items created at the till could never be sold) and B9 (htmx swaps silently dropped every till error message). **Session 21:** a bug sweep driven by the developer's own walkthrough screenshots — 8 real bugs fixed and verified in a real browser (session 21 changelog), plus a plain-language field manual at `docs/field-manual.html` (untracked). Phase 3.5 built out sessions 13–19 (toolchain, Login, Till, Sale Complete, terminal ID, Stock, Refunds, landing page, htmx pass — §4i), then the Design System §13 DoD side-by-side (session 20, §4j) — fresh screenshots of every screen plus an actually-rendered receipt PDF against all 9 reference images, not a documentation exercise. Found and fixed three real issues (two undersized/no-hover buttons, a receipt footer line that ran off the page, fixed with real word-wrapping + regression tests) and restored two missing Login details. One genuine tension between ADR-0006 (prototype pixel-fidelity) and the Design System's written 44px touch-target rule was put to the client rather than picked unilaterally: **keep the prototype-exact stepper size, no change** — recorded with rationale. **Phase 3.5 is now formally closed.** `ruff` clean, **245 tests green, 95% coverage**. |
| **Last session** | 2026-12-17 (session 42 — **Sukoon 1.2.2 released**, tag `v1.2.2`: a deactivated barcode no longer rings up its product, found by the developer's end-to-end test of 1.2.1; 1.2.1 itself was never sent) |
| **Next action** | **Send the client 1.2.2:** `Sukoon-Setup-1.2.2.exe` (SHA-256 `faa11698…eccd`, the developer's `dist/installer/`), `docs/handover/Sukoon-Upgrade-to-1.2.2.pdf`, Haseeb's pack **v3** CSV and his two test sheets (developer's machine only — the repo is public; see `docs/handover/README.md`). **Ask back:** the shelf-check results (30 Y/N) and whether every label on the test sheet scans; tell Haseeb. Then revise the owner's manual for 1.2.x's stock rule. Still open: the O-25 test-print photo; O-23 (WhatsApp), O-27 (acceptance). |

## 2. Decisions made so far

| ADR | Decision | Status |
|---|---|---|
| [0001](adr/0001-technology-stack.md) | Technology stack — Flask + SQLite + htmx/Alpine/Tailwind, PyInstaller + Inno Setup | **Accepted** |
| [0002](adr/0002-initial-data-model.md) | Initial data model (original draft) | **Superseded by 0016** |
| [0003](adr/0003-module-boundaries.md) | Module boundaries — layered tree, `services/` never imports Flask | **Accepted** |
| [0016](adr/0016-consolidated-data-model.md) | **Consolidated schema** — every table as it now stands, all nine amendments merged, three prose-only gaps closed, invoice-counter yearly reset | **Accepted** |
| [0004](adr/0004-quantity-representation.md) | Quantity stored as integer thousandths of a unit; `allows_fractional` is presentation-only | **Accepted** |
| [0005](adr/0005-weighed-item-entry.md) | Weighed items entered manually by weight or by amount; scan becomes a resolver chain; scale hardware deferred behind a seam | **Accepted** |
| [0006](adr/0006-document-authority.md) | Development Specification outranks the Design System on all technical matters; prototype is a style reference | **Accepted** |
| [0007](adr/0007-money-rounding.md) | Money stored in paisa but always whole rupees; round half-up once per line; typed amount is authoritative | **Accepted** |
| [0008](adr/0008-authentication-and-access-control.md) | Passwords for all users (no PIN); permission table; step-up auth for destructive actions; no discount feature | **Accepted** |
| [0009](adr/0009-multiple-barcodes-per-product.md) | A product has many barcodes, each optionally carrying a price override; stock stays one number | **Accepted** |
| [0010](adr/0010-label-production.md) | Labels are generated as an A4 PDF sheet printed on adhesive paper; no label printer purchased | **Accepted** |
| [0011](adr/0011-catalog-onboarding.md) | Bulk-entry screen plus scan-as-you-go with provisional products; a Cashier may create provisional products only | **Accepted** |
| [0012](adr/0012-product-field-requirements.md) | Product fields in three tiers; name and price always required; cost/category/threshold nullable; SKU nullable and deferred | **Accepted** |
| [0013](adr/0013-customer-phone-identity.md) | Phone duplicates flagged not constrained; numbers normalised; unverified numbers receive no financial detail | **Accepted** |
| [0014](adr/0014-credit-limit-enforcement.md) | Credit limit blocks a Cashier; Admin may override with step-up; override recorded on the ledger | **Accepted** |
| [0015](adr/0015-credit-terms-and-overdue-tracking.md) | Overdue = balance outstanding past credit terms since the last real payment (not refund/adjustment); FIFO rejected | **Accepted** |
| [0017](adr/0017-auth-implementation-parameters.md) | Phase 1 auth parameters — the v1 permission catalogue, lockout defaults (5 attempts / 15 min), 10-hour session, name-or-initials login, `role_permission` surrogate key, model-level CHECKs | **Accepted** |
| [0018](adr/0018-product-identity-codes.md) | Product identity codes — auto-generated category-prefixed SKU (`OIL-5021`), internal barcodes are Code 128 with an `SK-` prefix; `labels.py` in `receipts/`, new `settings_service`. Resolves O-17 | **Accepted** |
| [0019](adr/0019-phase-2-authorization.md) | Phase 2 authz — `catalog.manage` + `stock.adjust`, Admin-only; sell-price change and price-override barcode stay step-up. Clarifies ADR-0008 §4's loose "Phase 3" attribution | **Accepted** |
| [0020](adr/0020-phase-3-refund-and-discount-policy.md) | Phase 3 gate — no discounts (confirmed); refund = Cashier initiates / Admin approves + step-up; original invoice required, partial refunds, auto-restock (+ damaged flag), ledger reversal for credit sales; new `refund`/`refund_item` tables; `catalog.manage`/`stock.adjust` stay coarse. Refines ADR-0008 §4, resolves O-7 | **Accepted** |
| [0021](adr/0021-invoicing-module-purity.md) | `invoicing.py` stays pure (rule 3 wins over ADR-0003's contradictory module-list gloss); the atomic invoice claim lives in `sales_service` | **Accepted** |
| [0022](adr/0022-dedicated-visual-pass.md) | Phases 1–3 stay functional HTML; **one dedicated visual pass ("Phase 3.5") after Phase 3, before Phase 4** converts every template to the Design System; Phases 4–6 built styled from the start. Deviates from Dev Spec §5.1's style-as-you-go | **Accepted** |
| [0023](adr/0023-till-terminal-identification.md) | A till names itself once via a long-lived cookie (not at login, not server config); `sale.terminal_label` finally populated; shown on Sale Complete + both receipt renderers. Resolves O-8's labelling half; live terminal status stays open | **Accepted** |
| [0024](adr/0024-shop-timezone.md) | Times stay stored UTC; everything a person reads (screens, receipts, the invoice year) is in one fixed shop timezone, `shop.timezone`, default Asia/Karachi — not each PC's Windows zone. `tzdata` added for Windows. Resolves O-21 | **Accepted** |
| [0025](adr/0025-stock-limits-at-the-till.md) | The cart is capped at a *counted* product's stock (+ disables, refusals name the product, enforced server-side); a *never-counted* product is uncapped and its shortfall is booked "found at the till" at checkout. Fixes the latent ADR-0011 §2 bug (till-created items could never sell). Resolves O-22 | **Accepted** |
| [0026](adr/0026-phase-4-khata-policy.md) | Phase 4 Khata policy — client: Cashier+Admin record payments; new Khatas start at a Rs 10,000 default limit; cash/bank transfer/JazzCash-Easypaisa/card; A4 PDF statements for any staff. Proposed defaults recorded: five permission codes, over-limit approval by an Admin's name+password at the till, overpayment kept as explicit credit, delete blocked unless zero and archive-not-delete with history | **Accepted** |
| [0027](adr/0027-whatsapp-provider-and-account.md) | Meta WhatsApp Cloud API directly; the owner's Meta Business account in the shop's name; a new SIM; the owner's international card; fake provider behind the adapter | **Accepted** |
| [0028](adr/0028-whatsapp-consent-and-eligibility.md) | "Send updates on WhatsApp" tick (starts unticked; migration); no tick = nothing sent; ticked+unconfirmed = account notice only; eligibility re-checked before sending; a changed number clears the tick. Narrows ADR-0013 §4 | **Accepted** |
| [0029](adr/0029-message-delivery-retry-and-pause.md) | 'Sent' = accepted by the API (no webhooks); five outcome classes; backoff 1m/5m/30m/2h/6h then failed; no-connection doesn't use an attempt; age limits 48h/7d/7d/24h; account-level errors pause the queue with an Admin banner and auto-resume | **Accepted** |
| [0030](adr/0030-whatsapp-message-content.md) | English; credit-sale notice shows item count, never names (**deliberate spec deviation**); statement = summary + PDF; every message names the shop's reply-to number (required); approved wording for four templates | **Accepted** |
| [0031](adr/0031-message-scheduling-and-cadence.md) | Triggers and dedupe keys; statements 09:00 on the 1st with catch-up until the 8th; overdue check 11:00, at most weekly, none within 3 days of a statement (**resolves O-20**); Send reminder is Admin-only under the same limits | **Accepted** |
| [0032](adr/0032-payment-receipt-message.md) | **Scope addition:** a payment receipt message (48h age limit, approved wording); refunds send nothing | **Accepted** |
| [0033](adr/0033-whatsapp-operational-safety.md) | Access key DPAPI-encrypted, set by an Admin in Sukoon, never in the DB (first answer — a developer config file — reversed over the ADR-0027 conflict); starts off, off = nothing queued; daily cap 200 pauses; Admin Messages screen + one status line per Khata; one-worker lock + atomic claim; a crash mid-send is never resent ('outcome unknown'); Admin Send test | **Accepted** |
| [0034](adr/0034-phase-6-reporting-policy.md) | Reports and Insights are Admin-only (`report.view`); profit is **estimated at today's cost prices**, always labelled, with lines lacking a cost price excluded and coverage stated (client's choices). Proposed defaults: Today / This week (Monday start) / This month + custom dates in shop time (**resolves O-10**); comparison to the same point last period; refunds counted when approved; stock and credit point-in-time; screen = CSV = PDF from one document; stock value uses the money rounding rule | **Accepted** |
| [0035](adr/0035-how-sukoon-starts-on-windows.md) | Sukoon's server starts **at boot**, not on login, as a background task under a **dedicated account with a stored password** — which is what keeps user-scope DPAPI working (measured: it fails `0x5` under a credential-less logon). Window separate from server; Waitress ships, never the dev server | **Accepted** |
| [0036](adr/0036-where-the-shops-data-lives.md) | `C:\ProgramData\Sukoon\`, fixed and not configurable; ACLs grant the Sukoon account only; **uninstall keeps the data** | **Accepted** |
| [0037](adr/0037-offsite-backup-and-restore.md) | Encrypted SQLite snapshot to object storage **every 15 min** in trading hours + closing + pre-upgrade; printed **recovery sheet**; **weekly self-check**; full restore drill before handover. Neon mirror and Litestream both rejected, with reasons. **Resolves O-24** | **Accepted** |
| [0038](adr/0038-packaging-installation-and-delivery.md) | PyInstaller + Inno Setup + pywebview; **one-time setup screen** creates the first Admin; generated `SECRET_KEY`; no sample data; **two supported network setups** — router-reserved address, or a fixed Windows address for a shop with no usable router; **no auto-update**; **unsigned** installer; clean-machine test by snapshot-and-revert, with its weakness recorded | **Accepted** |
| [0039](adr/0039-receipt-printing-on-windows.md) | Print through the **Windows spooler**, not raw USB; the printer must be **machine-installed** or the background account may not see it (**untested — O-25**); failures visible, never blocking a sale | **Accepted** |
| [0040](adr/0040-staff-accounts.md) | An Admin adds staff (new `staff.manage`, step-up); accounts are **deactivated, never deleted**; the **last active Admin** cannot be switched off or demoted; names and initials stay distinct; a password reset clears a lockout. **No self-service recovery — two Admins required at install** | **Accepted** |
| [0041](adr/0041-backup-key-recovery.md) | A key this PC can't unlock is explained, never a crash, and **never silently replaced**; the Settings screen takes the key back from the printed **recovery sheet**; "start a new key" is deliberate, behind step-up, and warns that older offsite backups stay locked. Amends ADR-0037 §5 | **Accepted** |
| [0042](adr/0042-several-khatas-on-one-number.md) | **Several Khatas on one phone number** — one person keeps separate Khatas (home, office, a brother's), told apart by an optional **label** ("Ali Raza (Home)"); name+label unique per number; each Khata its own limit; a confirmed number carries over (`same_number`), WhatsApp agreement never does; every money message names the Khata. Amends ADR-0013 §1/§3 and ADR-0030 §6 | **Accepted** |
| [0043](adr/0043-product-spreadsheet-import.md) | Product spreadsheet import: staged rows, the owner chooses between differing same-name rows, prices rows without one, "Add to stock" all-or-nothing, worklist, undo. **Amended by 0044** (paisa kept) **and 0048** (barcodes imported) | **Accepted** |
| [0044](adr/0044-paisa-in-product-prices.md) | Paisa kept in product prices, not rounded | **Accepted** |
| [0045](adr/0045-round-the-bill-not-the-line.md) | Round the bill, not the line | **Superseded by 0046** |
| [0046](adr/0046-exact-amounts-and-store-style-receipt.md) | Exact amounts everywhere; the store-style receipt | **Accepted** |
| [0047](adr/0047-nothing-sells-from-an-empty-shelf.md) | Every product capped at its stock; the till never creates a product. **§1 superseded by 0049; §2 has one exception, 0050** | **Accepted (amended)** |
| [0048](adr/0048-barcodes-in-the-product-import.md) | The import reads an optional **Barcode** column as text; a barcode not attached is listed with why, never lost; same-name rows' barcodes go to the kept product; barcodes **found online are attached but flagged** until scanned on the shelf; undo removes them; **UPC-A and its 13-digit form are one barcode** | **Accepted** |
| [0049](adr/0049-uncounted-products-sell.md) | A **never-counted product sells** again (ADR-0025 §3–4 restored): shortfall booked "found at the till"; counted products stay capped | **Accepted** |
| [0050](adr/0050-pricing-a-parked-item-at-the-till.md) | Scanning a parked import row's barcode asks for a price; an **Admin approves at the till** with name + password, the product is created with its barcode and sold | **Accepted** |

(Historical rule, now satisfied: no ADR could move to **Accepted** until the Phase 0
grill session had run. It ran on 2026-09-10; ADR-0017 onward are ordinary Phase-N
decisions.)

## 3. Open questions awaiting human decision

### Blocking — Phase 0 cannot close

**B-1 — The `grill-with-docs` skill was not installed; a scaffold is now in place.**
Verified on 2026-09-06 that no `grill-with-docs` skill existed anywhere on this
machine — not under `~/.claude`, not in any plugin marketplace, not in the Cursor
skills directory. The skill is `disable-model-invocation: true`, so it is
human-invoked by design and the agent could not trigger it regardless.

Resolution chosen by the human: install it and run it. A scaffold now exists at
`~/.claude/skills/grill-with-docs/SKILL.md`. Its **frontmatter is reproduced exactly**
from Development Specification 1. Its **body was written by Claude**, because the
original body was not present on this machine or in any supplied document — that
provenance is stated in a note at the top of the file itself. If the original skill
body is found, it should replace the reconstruction.

Phase 0 remains open until the session has actually been run and ADR-0001, 0002 and
0003 have moved from Proposed to Accepted.

**B-2 — Development machine is Linux; the delivery target is Windows.**
This machine is Ubuntu 24.04 with Python 3.12. Phases 0–6 are unaffected: Flask,
SQLite, and the whole test suite run identically. Phase 7 cannot be done here at
all — PyInstaller produces host-platform binaries, Inno Setup is Windows-only,
pywebview needs the Windows WebView2 runtime, and every Phase 7 test is a clean-VM
Windows test. A Windows machine or VM must exist before Phase 7 starts. Flagging it
now rather than at Phase 7 so it can be arranged in parallel.

Note also that the stack pins Python **3.11+** and this machine has **3.12.3**. That
satisfies the floor, but the version the installer ships must be pinned and matched
deliberately at Phase 7, not inherited from whatever the dev machine had.

### Design and data-model questions for the grill session

Carried from ADR-0002. Each needs a decision; several will need their own ADR.

- ~~**O-1 — PIN or password?**~~ **RESOLVED 2026-09-08.** Passwords for every user;
  no PIN is built. Permission table from Phase 1; step-up re-authentication for
  destructive actions. Edit-price and refunds are Admin-only. See
  [ADR-0008](adr/0008-authentication-and-access-control.md), Accepted.
- ~~**O-2 — Fractional quantities.**~~ **RESOLVED 2026-09-08.** The shop sells both
  loose goods (weighed on a scale) and sealed packs. All quantities are stored as
  integer thousandths of a unit with a per-product `allows_fractional` presentation
  flag. See [ADR-0004](adr/0004-quantity-representation.md), Accepted.
- ~~**O-3 — Tax.**~~ **RESOLVED 2026-09-10.** Prices already include tax; the system
  computes nothing. `sale.tax_paisa` retained fixed at zero, same treatment as
  `discount_paisa`. See ADR-0008 addendum, Accepted.
- ~~**O-4 — Duplicate customers.**~~ **RESOLVED 2026-09-09.** Flagged, not
  constrained; different customers may share a number. Numbers are normalised before
  matching. New client requirement added: a number must be confirmed as the
  customer's own, and an unverified number receives no balances or amounts. See
  [ADR-0013](adr/0013-customer-phone-identity.md), Accepted.
- **O-18 — OTP phone verification.** *(Trigger sharpened 2026-09-14, Phase 5 grill: stays deferred; revisit when a wrong-number incident is reported — a notice or balance reached someone other than the customer — or the client asks for it. Phase 5 completing is no longer a trigger by itself.)* Reserved as `phone_verified_method = 'otp'` but
  not built in v1: it needs internet when a Khata is opened, costs a provider message,
  and the WhatsApp adapter does not exist until Phase 5. **Trigger:** Phase 5
  completing plus the client wanting stronger proof than in-person confirmation.
- ~~**O-5 — Discounts and "loyalty".**~~ **RESOLVED 2026-09-08.** No discount
  mechanism is built. The prototype's "Loyalty discount applied" is mock dressing.
  A reduced price is handled by relabelling goods with a new barcode at the lower
  price; the data model for that is the next open question. See ADR-0008.
- ~~**O-6 — Credit limit.**~~ **RESOLVED 2026-09-10.** Blocks a Cashier; an Admin
  may override with step-up re-authentication; the override is recorded on the
  ledger with the authorising Admin's identity. See
  [ADR-0014](adr/0014-credit-limit-enforcement.md), Accepted.
- ~~**O-19 — Credit terms aging method.**~~ **RESOLVED 2026-09-10.** Account-level
  staleness, not FIFO. A customer is overdue if their balance is positive and their
  most recent genuine `payment` (or, failing that, their first `credit_sale`) is
  older than `credit_terms_days`. A refund or an adjustment does not reset the clock.
  See [ADR-0015](adr/0015-credit-terms-and-overdue-tracking.md), Accepted.
- ~~**O-20 — Overdue reminder and monthly statement scheduling may collide.**~~ **RESOLVED 2026-09-14** → [ADR-0031](adr/0031-message-scheduling-and-cadence.md): no reminder within 3 days of a statement, and at most one reminder per 7 days. Both are
  separate APScheduler jobs against the same customer. A customer overdue and due a
  statement in the same week should not receive two uncoordinated WhatsApp messages.
  Not yet resolved; noted while writing ADR-0015 rather than discovered at Phase 5.
- **O-23 — Meta platform facts the Phase 5 decisions rely on but nobody has confirmed — and Phase 5's first real send.**
  *(2026-10-13: the template wording to submit is now [ADR-0042](adr/0042-several-khatas-on-one-number.md) §7 — every money message names the Khata — not ADR-0030 §6 as first written.)*
  **Hard rule: WhatsApp sending is not switched on in the shop until this is done**: one real
  send through the owner's account, delivery confirmed on a phone, and the log entry checked
  (the Development Specification's Phase 5 verification step, deferred at the gate on 2026-09-15).
  Owner: the developer, with the client. **Trigger: when the owner's Meta Business account
  is created — before the real adapter's first send.** Each was marked **(verify)** in
  ADR-0027…0033: per-message pricing for Pakistan (and whether a statement's PDF costs
  extra); messaging limits for a new account — **if a new account can only message a small
  number of customers per day, the statements on the 1st could exceed it** (they'd show as
  rate-limit errors and retry, but check the tier against the Khata count); business
  verification requirements; that a number registered to the API can't also be used in the
  WhatsApp app; template category and approval turnaround; the message body length limit;
  that a free, send-nothing call exists for the resume check (ADR-0029 §9) — the adapter uses `GET /{phone-number-id}?fields=display_phone_number`; **the Graph API version** (`v23.0` default, `WHATSAPP_API_VERSION`); **every Meta error code in `providers/meta.py`'s classification table** (written from memory — a wrong mapping could mark a broken account as merely retryable, or the reverse); the template payload shape for a document header; the media-upload endpoint and whether a PDF costs extra; that a send's
  outcome can't be queried after a crash (ADR-0033 §9 — if it can, "outcome unknown" could
  become resolvable); the WhatsApp policy's current consent wording (ADR-0028); the mobile
  operator's SIM inactivity rule (ADR-0027). Any fact that turns out false reopens the ADR
  that relied on it.

- ~~**O-24 — Offsite backup: the client asked for the local database to be copied to Neon.**~~
  **RESOLVED 2026-09-17** → [ADR-0037](adr/0037-offsite-backup-and-restore.md): an encrypted
  SQLite snapshot to object storage every 15 minutes in trading hours, a printed recovery sheet,
  a weekly self-check and a full restore drill. Neon's row mirror lost on schema duplication and
  a converter-shaped restore path; **Litestream** — the client's first choice, and the better
  design — lost only to its own release notes (Windows not officially supported), which is why
  it was checked rather than assumed.
- **O-27 — Go-live in two days (2026-09-19), replacing paper from day one — a client decision
  recorded with its risks.** Asked 2026-09-17 what "delivery" meant; offered a supervised trial
  alongside paper (recommended), a full go-live, or a demo with installation later. **The client
  chose full go-live.** Knowingly accepted, and to be revisited if any of these bites:
  1. **Phase 8 (integration testing and client acceptance) has not happened** — the shop is the
     first real test.
  2. **Offsite backup (ADR-0037) cannot exist at go-live** — its storage account is O-26. Until
     then backups are **local to the shop PC**, so a dead disk, theft or fire loses the books.
     Local backups are built first; offsite follows as soon as the account exists.
  3. **Printing on the shop's own printer is unverified** (O-25); PDF receipts are the fallback.
  4. **WhatsApp stays off** (O-23's hard rule) — which also means ADR-0035's DPAPI/boot-account
     question cannot break go-live.
  **Not skipped despite the deadline:** a backup before every migration, CSRF protection before
  Sukoon is on the shop network, a clean-machine install test, and one rehearsed restore.
  **Owner: the client and developer. Trigger to revisit: any data loss or wrong balance in the
  first two weeks — the paper method comes back until the cause is found.**
- ~~**O-28 — Importing the client's product spreadsheet.**~~ **RESOLVED 2026-10-28** →
  [ADR-0043](adr/0043-product-spreadsheet-import.md), **built (not yet released)**. The developer
  asked for it to be built on 2026-10-28 rather than held for the client's confirmation. The
  2026-10-23 decisions stand: categories mapped by the developer (`docs/import/category-mapping.csv`,
  `correct_category` **filled in 2026-10-28 with Claude's first pass, 261 spellings → 74 categories, for the developer to review**; the import file is regenerated from it); the owner chooses
  each duplicate group that differs (identical copies collapse by themselves); rows that look wrong
  import as "Needs completing". Barcodes are **not** imported: the cleaned file
  `docs/import/sukoon-products-import.csv` (8,111 rows) has no barcode column; they are scanned on
  in the worklist. **Still asked of the client, still useful:** a fresh export straight from the
  old system (would restore most barcodes — a later change could read a barcode column), and
  stock counts (the file has none; products import at zero stock).
- **O-25 — The shop's receipt printer model is unknown.** The client says it is a **USB thermal
  printer** ([ADR-0039](adr/0039-receipt-printing-on-windows.md)); the make and model are still
  needed, and with them the one genuinely untested assumption in the printing path: **whether a
  machine-installed printer is visible to Sukoon's background account**. If it is not, receipts
  print while the owner is signed in and silently fall back to PDF when they are not.
  **Owner: the developer, with the shop. Trigger: before the printing work in Phase 7 is built.**
  **Update 2026-10-23:** the model is a **Black Copper BC-85ACG1** (80 mm, USB + serial + LAN,
  OPOS driver), from a photo of its box; no published specs found. A printed receipt showed the shop
  name not bold or enlarged and a 42-column layout leaving empty space on 80 mm paper (the printer
  likely fits 48 — unverified). Asked of the shop: a photo of the printer's self-test page, the
  Settings → receipt printer section, the printer's back panel, and whether it can take a network
  cable (network printing on port 9100 would bypass the Windows driver). **No code changed;
  waiting on the client.**
  **Update 2026-10-28:** configured for 80 mm without them — 48 characters a line by default, a
  Settings choice of 48/42/32, a larger bold shop name, and rulers on the test print (session 38).
  Still to confirm on the real printer with a test print.
  **Photos from the shop, 2026-10-28:** the back panel has **USB-B, an RJ11 cash-drawer port and power
  only — no LAN, no serial**, so network printing is out; the Windows-printer path stays. Two 1.1.0
  test prints show Sukoon prints through the driver and the printer honours ESC a (centring) but
  **ignored ESC ! (size)** — the shop name came out normal size. Fixed: size now sent with **GS !**,
  bold as both ESC E and ESC G. Width estimate from the slip (39 characters ≈ 80 % of the line) fits
  the 48 default. **Still to confirm:** the new test print (rulers, large name) after 1.2.0 is installed.
- ~~**O-26 — Storage provider, account and cost for the offsite backup.**~~ **RESOLVED 2026-09-18:**
  the client created a **Cloudflare R2** bucket in their own account and set it up in Sukoon. Proven
  end to end against the real service **by the client, not by a stand-in**: a backup was uploaded,
  then brought back, decrypted, opened and its **9 sales** counted (`offsite-status.json`, 00:21 and
  00:36 UTC). Still open in the same sense as ADR-0027's WhatsApp account: whose card pays for it
  after handover.
- ~~**O-21 — Every timestamp displays in UTC, including on receipts.**~~ **RESOLVED 2026-09-14** → [ADR-0024](adr/0024-shop-timezone.md): fixed shop timezone (client's choice), default Asia/Karachi; the invoice year follows it too. Stored UTC
  (correct — `models/base.py::utcnow`), but rendered with a bare `strftime`: stock
  movement history, the pending-refunds list, and the **printed/PDF receipt** all show
  UTC. Pakistan is UTC+5 with no DST, so a 6:54 pm sale prints as 13:54. Found
  session 21. Needs a decision before a fix: convert to the **shop PC's local time**,
  or to a **fixed `shop.timezone` setting** (default `Asia/Karachi`)? The setting is
  more predictable on a misconfigured PC clock-zone; local time needs no setting.
- ~~**O-22 — Should the till warn when an out-of-stock item goes into the cart?**~~ **RESOLVED 2026-09-14** → [ADR-0025](adr/0025-stock-limits-at-the-till.md): + stops at a counted level (client's rule); never-counted items uncapped, booked as found (client's choice).
  Today the cart accepts it silently; `record_sale` refuses at checkout with
  "Only 0 bottle in stock." (books never go negative — the important half). But the
  refusal arrives after the customer has queued, and the message doesn't name the
  product. Options: warn at add time; block at add time; or allow and keep the
  checkout refusal (shops genuinely sell from deliveries not yet booked in — though
  that would then need an override, since stock can't go below zero). Client call.
  Found session 21 (field manual D5). Whatever the answer, the checkout message
  should name the product — a small fix worth doing either way.
- ~~**O-11 — The fractional cart row is undesigned.**~~ **RESOLVED 2026-09-11.**
  Designed: a loose product (`allows_fractional = 1`) row replaces the stepper with
  an inline-expanding control — a two-segment **Weight (kg) / Amount (Rs)** toggle
  (same component as the Add Stock modal), one input, the other direction shown as a
  live `≈` preview. Added-but-not-yet-weighed rows commit in an amber **"needs
  weight"** state; checkout is blocked until every loose line has a quantity.
  Collapses to a compact `0.750 kg` / `Rs 200 · by amount` pill once filled. Mockups:
  `docs/design/drafts/till-fractional-cart/`. Recorded in §4b.
- **O-12 — Scale hardware integration is deferred.** Trigger: the shop acquires a
  scale and states the model, since both the label barcode format and the serial
  protocol are manufacturer-specific. Seams are in place (ADR-0005); nothing is built.
- ~~**O-13 — Reduced-price relabelling has no data model.**~~ **RESOLVED 2026-09-08.**
  A product has many barcodes via a `product_barcode` table, each optionally carrying
  a `price_override_paisa`. Stock remains a single number.
  See [ADR-0009](adr/0009-multiple-barcodes-per-product.md), Accepted.
- ~~**O-14 — How the physical label is produced.**~~ **RESOLVED 2026-09-09.** Sukoon
  generates an A4 label sheet as a PDF, printed on adhesive sticker paper with any
  ordinary printer. No label printer is bought. Revisit trigger: label printing
  becoming a daily routine. See [ADR-0010](adr/0010-label-production.md), Accepted.
- ~~**O-15 — Initial catalog onboarding is unplanned.**~~ **RESOLVED 2026-09-09.**
  A bulk-entry screen plus scan-as-you-go with provisional products. No CSV importer;
  trigger is the client producing an actual file. See
  [ADR-0011](adr/0011-catalog-onboarding.md), Accepted.
- ~~**O-16 — May a Cashier create a provisional product?**~~ **RESOLVED 2026-09-09.**
  Yes, and only a provisional one. Flagged, attributed, listed under "Needs
  completing", excluded from margin reporting. No approval queue, no guessed cost, no
  cap. See [ADR-0011](adr/0011-catalog-onboarding.md).
- ~~**O-17 — Does the shop use its own SKU codes?**~~ **RESOLVED 2026-09-10.** Yes.
  Sukoon auto-generates a category-prefixed SKU (`OIL-5021` style) on product create,
  editable by an Admin, shop-wide running number. See
  [ADR-0018](adr/0018-product-identity-codes.md), Accepted.
- ~~**O-7 — Refunds have no design.**~~ **RESOLVED 2026-09-11 (policy + data model).**
  The Phase 3 gate settled the refund flow: Cashier initiates, Admin approves with
  step-up; original invoice required; partial refunds allowed; refunded goods
  auto-restock (per-line damaged flag); credit-sale refunds reverse the ledger. New
  `refund` / `refund_item` tables (new migration). See
  [ADR-0020](adr/0020-phase-3-refund-and-discount-policy.md), Accepted. **The
  screen's visual design is done too now** (session 17, Phase 3.5, §4i) — no
  reference screenshot exists for Refunds, so it uses the established
  card/panel/pill vocabulary consistently (ADR-0006 rule 4) rather than a literal
  mock recreation.
- **O-8 — Second terminal registration.** *(Partially resolved 2026-09-12.)* The
  Settings mock lists "Second Till (Terminal 2) — Checking…", implying terminals
  register and report health. Put to the client as a scoped choice; they chose the
  narrowest option — **identify which till rang up each sale**, not live
  registration/health-monitoring, and explicitly not independent/offline tills
  (ruled out as contradicting ADR-0001). See
  [ADR-0023](adr/0023-till-terminal-identification.md): a till names itself once
  via a cookie, `sale.terminal_label` is populated, shown on Sale Complete and both
  receipts. **Still open:** the live "Checking…" health-status half of the mock —
  no `terminal` table, no heartbeat, nothing server-side tracks which tills exist.
  Revisit if that's ever actually wanted.
- ~~**O-9 — Sale Complete auto-advance.**~~ **RESOLVED 2026-09-11.** The countdown is
  real (follows the Design System text; the prototype's silence is not a decision per
  ADR-0006). A quiet progress ring on "Start next sale" advances after **~8 seconds**;
  any key or tap cancels it and keeps the calm screen. Recorded in §4b. Mockup in
  `docs/design/drafts/till-fractional-cart/SaleComplete.dc.html`.
- ~~**O-10 — Insights date range.**~~ **RESOLVED 2026-09-15** → [ADR-0034](adr/0034-phase-6-reporting-policy.md) §3: in scope, because the Development Specification's Phase 6 step 3 requires date-range filters; presets plus a custom from–to. The Insights screenshot shows
  Today / This week / This month controls; the prototype omits them. In scope for
  Phase 6 or not?

## 4. Known issues and deferred work

- **The Windows test run is slow and timing-sensitive when the VM is busy (found 2026-10-14).**
  The same suite took 31.5 min with 2 timing failures (the 1 s report budget; the 90 s startup
  refusal), then 9 min 40 s with none, on identical code. A third timing test failed once inside a
  file run, and 12 isolated startup runs, 6 on the 1.0.0 code, all passed. Not a code regression;
  if it recurs, check what else the VM is doing (an installed Sukoon was running beside the tests).
- **A successful upgrade's "Backed up …" and "Database upgraded …" lines don't reach `sukoon.log`**
  (found 2026-10-14). `startup.prepare_database` logs through the module logger, which reaches the
  console only; the same gap `run.py` fixed for refusals. The backup file itself is proof it was
  taken, and a *failed* upgrade is logged. Small fix; not done in the release.

- **Deferred permission codes (from ADR-0017 / ADR-0008 §4).** Product/stock codes
  were assigned in Phase 2 (ADR-0019). The Phase 3 gate assigned **refund**
  (ADR-0020): `sale.refund_initiate` for a Cashier, `sale.refund` + step-up for an
  Admin approval. Still unissued, awaiting their own decisions: **voiding a completed
  sale, adjusting a ledger entry, recording a Khata payment, exporting data.** When
  a decision lands, update `sukoon/services/permissions.py` (the seed is
  dict-driven — no code change there) and re-run `flask seed`.
- **`flask run` runs no background jobs** — no WhatsApp worker, statements or reminders.
  Use `python -m sukoon.run` (README). Deliberate: jobs start only from an explicit
  launcher, so `flask db upgrade`/`flask seed` never send (ADR-0033 §7). Phase 7's
  Windows launcher calls the same `start_scheduler`.
- **Estimated profit moves with cost prices (ADR-0034, accepted).** Sales don't record cost
  at the time of sale, so a past period's estimated profit changes when a cost price changes.
  Labelled on every screen. **Trigger to revisit:** the owner finds it misleading or asks for
  exact profit — recording cost at sale changes ADR-0016 and needs a grill session.
- ~~**Windows-only code paths are untested on this Linux machine:** DPAPI key encryption
  (`secret_store._dpapi`) and the `msvcrt` worker lock.~~ **EXERCISED 2026-09-16 (session 29)**
  on a Windows 11 VM (Python 3.12.10): both ran for the first time. The `msvcrt` lock gives
  real mutual exclusion between processes, and a killed holder's lock is freed by Windows in
  **~0.1 s**. **DPAPI is conditional, and session 29's claim that it simply "works" was too
  broad — corrected 2026-09-17 (session 30): user-scope DPAPI needs a logon that carried the
  account's password.** Measured with `CryptProtectData` directly: from a key-authenticated
  SSH session with nobody signed in at the console it fails with `0x5` (access denied), and
  the same call in the same kind of session succeeds the moment the account is signed in at
  the console. Session 29's run passed only because the developer happened to be signed in
  at the VM window at the time. Machine-scope DPAPI (`CRYPTPROTECT_LOCAL_MACHINE`) succeeds
  in both cases — it is not bound to the user's password, which is also why it is weaker.
  **This constrains Phase 7's D2 (see the proposal): a background task that runs without
  stored credentials cannot read the WhatsApp key, and messages would stop silently after
  every reboot.** When DPAPI fails, Sukoon raises `KeyStoreError` and the Messages screen
  shows it — it does not corrupt or half-save the key. Full suite on Windows: **494 passed, 2 failed, 1 skipped**
  — and **both failures are in the tests, not in Sukoon** (see the two entries below). The
  installer itself is still unbuilt and untested (Phase 7).
- **No form in Sukoon carries a CSRF token.** Found 2026-09-17 while building the setup screen:
  every state-changing form trusts the session cookie alone. Harmless on the developer's
  localhost; Phase 7 puts Sukoon on the shop's network, where a till is an ordinary browser.
  **Partly mitigated now:** the session cookie is explicitly `SameSite=Lax` and `HttpOnly`
  (previously left to Chromium's default, which allows top-level cross-site POSTs for two
  minutes after a cookie is set — exactly the state of a cashier who has just signed in), and
  the unauthenticated setup form checks `Origin` and local host. **Not done:** per-form tokens,
  which touch every template and every htmx request. **Trigger: before Sukoon is installed on
  the shop's network** — a Phase 7 task, not a Phase 8 one.
- **Two sign-in weaknesses fixed on the way (2026-09-17):** `/login?next=` followed any address,
  so a link could send a cashier who had just signed in to another site (an open redirect) —
  now only paths inside Sukoon; and `config._sqlite_uri` created `instance/` **at import time,
  in the current directory**, which would have crashed an installed copy started by Windows from
  `System32` before it knew where its data lives — now pure, and its docstring's claim about
  resolving against the project root is finally true.
- **Client-reported facts the Phase 7 decisions rest on, not verified by the developer:** the
  shop is on **fixed broadband** (which is why ADR-0037 keeps a 15-minute backup cadence at
  ~5 GB/month), the tills are wired **Ethernet** into a router whose settings can be reached
  (ADR-0038 §10), and the receipt printer is **USB** (O-25). If any turns out otherwise, the ADR
  that relied on it is reopened.
- ~~**Two tests fail on Windows for test-side reasons — fix before Phase 7 closes:**~~
  **FIXED 2026-09-17** (session 30, commit `d364359`): the lock test now waits to a deadline
  instead of racing Windows' asynchronous release, and every test that reads a project file says
  `encoding="utf-8"`. Windows: 496 passed, 1 skipped. Original description:
  1. `test_scheduler::test_a_crashed_holder_does_not_leave_a_stale_lock` re-acquires the lock
     immediately after `child.kill()`. Windows releases a terminated process's file locks
     *asynchronously*, so the check races; a measured probe re-acquired 0.1 s later. The test
     needs a short retry window on Windows, not a code change — mutual exclusion and crash
     recovery both work.
  2. `test_statements::test_statement_matches_the_hand_written_fixture[2026-10]` reads its
     fixture with `Path.read_text()` and no `encoding=`, so Windows decodes a UTF-8 `·` with
     the locale code page and the comparison fails. **Test-side only** — checked: the app's
     CSV export builds a string through `io.StringIO` and Flask encodes it UTF-8, and no
     app code reads or writes a text file without an explicit encoding.
- **Existing databases need `flask db upgrade` and `flask seed`** for Phase 5's migration
  (consent columns, message counter, statement runs) and two new permissions
  (`khata.send_reminder`, `whatsapp.manage`).
- **ADR-0016's test case "notification_type rejects a fourth value" was never written**, — *now written in Phase 5:* `test_notifications::test_an_unknown_message_type_is_refused`.
  and there is no database constraint on that column. Found in the Phase 5 grill. Phase 5
  adds validation in the queue service with a real test (ADR-0028 §4).
- **Ledger adjustments and paying out a credit are not built (ADR-0026).** A mistaken
  Khata payment can't yet be corrected, and a customer's credit can't be handed back as
  cash — both are "adjusting a ledger entry", whose permission still has no decision.
  Workaround today: none in the app. Needs a client decision before building.
- **"Send reminder" and the WhatsApp banner on the Khata screen are Phase 5.** Omitted
  rather than shown dead (§4b).
- **`flask seed --sample` creates no Khata customers.** Fake ledger history without
  real sales would be untrue data; a demo needs a few credit sales rung up by hand.
- **Stock screen can't yet tell "never counted" from "out of stock" (ADR-0025 follow-up).** A product nobody has stocked in shows 0 in coral with "restock", and counts in the Out of stock tile, though the till treats it as uncapped. Worth a small visual distinction (e.g. "not counted"); deferred, not blocking.
- **`instance/` dev databases are gitignored.** `flask db upgrade` writes
  `instance/sukoon.db` (+ `-wal`/`-shm`); none of it is committed. The migration
  scripts under `migrations/` **are** committed.

- **Prototype ships a dead stylesheet import.** `sukoon_prototype.html` contains
  `@import url('fonts_embed.css')` for a file that does not exist beside it; the
  five Inter weights are already inlined as base64 above it, so the prototype renders
  correctly and the import silently 404s. Harmless there — but it must not be carried
  into the real templates, where a missing local asset would be a genuine offline bug.
- ~~**Prototype fonts are `woff`, the spec asks for `woff2`.**~~ **RESOLVED
  2026-09-11 (Phase 3.5).** Inter 400/500/600/700/800 (Latin subset) bundled as
  woff2 in `sukoon/static/fonts/` from `@fontsource/inter`, `@font-face` in
  `static/css/input.css` — no CDN (Design System §10.1). The prototype's base64
  woff was not used.
- **Design assets are in place and verified.** All nine reference screenshots named
  in Design System 6 are present in `docs/design/` and are nine genuinely distinct
  images (confirmed by checksum — their identical file sizes are an artefact of the
  export tool, not duplication).
- **Prototype tokens verified against the specification.** All eighteen colour
  tokens in the prototype's `:root` match the Design System Appendix exactly, and
  the file makes zero external network requests. It is safe to treat as the literal
  source of truth for colour, radius, and shadow values, as 0 of the Design System
  instructs.

## 4b. Deliberate deviations from the design reference

Design System 13 requires every intentional departure from a reference screenshot to
be recorded here.

- **Insights (Figure 6) — built on the mock, with these departures (session 27).** Profit
  says *"At today's cost prices"* and how much of sales it covers (ADR-0034 §2) — the mock
  shows a bare margin. The comparison line reads "12.3% more than same day last week" rather
  than naming the weekday, and "Nothing to compare with" when last period had no sales, never
  a percentage from zero. This week / This month show **sales by day** in place of busiest
  hours. The mock's "View all 142" links to the Sales report. A line under the chart points to
  the Sales report's by-hour table: the pale context bars (the prototype's literal colour, per
  ADR-0006) measure 1.2:1 against the page, so the chart carries relief — hour labels, a
  labelled peak, a hover/focus readout, and that table.
- **Reports screen — no reference screenshot exists.** Established vocabulary: preset pills
  and a custom date pair, summary tiles, one table per section, Download CSV and PDF.
- **Messages screen (Phase 5) — no reference screenshot exists.** Built on the established
  vocabulary: a state panel (off / paused / on, with today's count against the cap), key,
  settings and test-send cards, and a filterable log. A Messages rail item for Admins, with
  a coral "!" while sending is paused.
- **Khata (Figure 4) — the mock's "A WhatsApp update was sent automatically after the last
  credit sale" banner is now a real one-line status** for every member of staff (sent,
  waiting, not sent with the reason, or updates off), with **Send reminder** on the same
  line for Admins — disabled with its reason ("Reminded 3 days ago") inside ADR-0031's limits.
- **Khata (Figure 4) — built on the mock, with these departures (session 23).**
  No **Send reminder** button and no "WhatsApp update was sent" banner — WhatsApp is
  Phase 5, and a button that does nothing would lie. An **In credit** tab beside
  All/Owing/Settled (shown only when someone is), because overpayment is an explicit
  state (Development Spec Phase 4). A **phone line** under the name with
  confirmed / not confirmed and one-tap confirmation (ADR-0013 §3). An **Edit** button
  beside Record payment. The mock's list-row `#089`-style numbers are omitted — they
  aren't anything a shopkeeper knows a customer by. "Export statement" became
  **Statement**, which opens a month-by-month view with the PDF download.
- **Till (Figure 2) — the customer chip is real.** Choosing Khata shows a search by
  name or number; the chosen customer replaces "Walk-in customer" in the chip, with
  their balance, the balance after this sale, their limit, and — when over — an Admin
  approval box. The prototype showed the chip static.
- **Stock (Figure 3) — "Out of stock" caption reads *reorder now*, not *reorder
  soon*; "Needs attention" counts only running-low items.** The prototype's tiles sat
  side by side with an out-of-stock item counted in both, so 3 out-of-stock items read
  as "Needs attention 3 · Out of stock 3" — six problems that were three. The glossary
  already defines out of stock as "distinct from merely low", so the tiles are now
  disjoint; and an item at zero needs reordering now. Session 21.
- **Till cash quick-amounts — the teal highlight follows the amount in the box.**
  The prototype paints the middle button teal as a static mock of "selected"; it
  never tracked state, so it claimed "next Rs 100" while the box held the exact
  amount. The shortcuts are also de-duplicated (exact, then next 100/500/1,000/5,000,
  first three distinct) and hidden on an empty cart. Session 21.
- **Login screen (Figure 1) — PIN pad replaced by a password field.** The avatar row,
  greeting, radial wash, and status line are unchanged. Auto-submit on the fourth
  digit is gone; submission is now explicit. Cause: the client chose passwords for all
  users over PIN quick-switch. See ADR-0008.
- **Till cart row — a fractional quantity control is added.** The prototype's
  whole-number stepper cannot express 1.5 kg. Sealed-pack products keep the stepper
  exactly as designed; loose products (`allows_fractional = 1`) gain typed weight
  and typed amount entry. Cause: the shop sells loose goods. See ADR-0004 and
  ADR-0005. **Designed 2026-09-11 (O-11 resolved):** the stepper's slot holds an
  inline-expanding control — a two-segment *Weight (kg) / Amount (Rs)* toggle (the
  Add Stock modal's segmented-control component), one input, a live `≈` preview of
  the other direction; collapses to a compact value pill once entered. A loose line
  with no quantity yet sits in an amber *"needs weight"* state and blocks checkout.
  Mockups: `docs/design/drafts/till-fractional-cart/` (published as an Artifact).
- **Till summary — the "Discounts" line is removed.** No discount mechanism exists in
  v1. See ADR-0008 and ADR-0020.
- **Sale Complete — an auto-advance countdown is added (O-9 resolved 2026-09-11).**
  The Design System (6, Figure 8) says the screen "offers an auto-advance countdown";
  the prototype omits it. Per ADR-0006 the prototype's omission is not a decision, so
  the Design System text governs: a quiet progress ring on "Start next sale" advances
  after ~8 seconds; any key or tap cancels it. Mockup:
  `docs/design/drafts/till-fractional-cart/SaleComplete.dc.html`.

### Module-list deviations from ADR-0003 (frozen at the Phase 0 gate)

ADR-0003's tree was confirmed "no additions/removals". Two Phase 2 additions,
recorded rather than smuggled (ADR-0018 §3):

- **`services/receipts/labels.py`** — label-sheet PDF + barcode images. A file in
  the existing `receipts/` package, not a new top-level module.
- **`services/settings_service.py`** — a thin typed accessor over the `setting` KV
  table. A genuine new module; it holds no policy and replaces every service
  poking `Setting` rows directly.

### Phase 2 UI deviations

- ~~**Stock screens are functional HTML, not the Design System's visual language.**~~
  **SUPERSEDED 2026-09-12 (Phase 3.5, session 16).** The Stock list now has the
  labelled stock-level bar and stat cards (Figure 3), and the Add Stock modal
  (Figure 7) is a real `<dialog>` with the segmented control and a live preview.
  See §4i.

### Phase 3 UI deviations

**The design DoD for Phases 1–3 is deferred to a single visual pass ("Phase 3.5")
after Phase 3 and before Phase 4 — [ADR-0022](adr/0022-dedicated-visual-pass.md),
Accepted.** Everything below is intentionally-unstyled and gets converted there.

- **The Till (Figure 2) and Sale Complete (Figure 8) are functional HTML.** Plain
  forms that reload, not the single-screen cart with live totals, the three payment
  pills, or the full-bleed calm moment. What is honoured: the scan field is the
  first control, sealed packs use a stepper, loose goods use the "needs weight" /
  typed-weight / typed-amount row from §4b (no toggle yet — both inputs shown),
  there is no discount line, and Sale Complete shows the invoice, change, and an
  8-second `meta refresh` in place of the O-9 auto-advance ring. The Tailwind/htmx
  pass and the §4b design are a later phase.
- **The cart is stored in the signed session, not a DB draft.** Simple and
  adequate for this shop's small carts; the cost is that a session lost mid-sale
  loses the cart (§5 Auth item, left unchecked). A `draft_sale` table is the fix
  if that becomes a real complaint.
- **The Khata customer is entered as a raw ID on the Till.** The customer picker
  (Figure 2's "Walk-in customer" chip) is Phase 4 work with the rest of Khata.

## 4d. Phase 0 Definition of Done — verified 2026-09-10

Per Development Specification, Phase 0. Every box below was independently checked,
not just written — see "how verified" for what was actually run.

- [x] Repository boots locally from a clean checkout with documented setup steps.
      **How verified:** copied the working tree to a scratch directory, deleted
      `.venv`, `.git`, `.env`, logs, and all caches, then followed `README.md`
      verbatim (venv, `pip install -r requirements-dev.txt`, `.env` from the
      example, generate a key). `./scripts/run_tests.sh` and a real
      `flask --app sukoon.app run` both passed from that clean copy, not the
      working copy already known to work.
- [x] `context.md`, `docs/adr/`, and `glossary.md` exist and are populated.
- [x] grill-with-docs session completed; the schema (ADR-0016, which supersedes
      ADR-0002) and stack (ADR-0001) are Accepted.
- [x] Module list and top-level data model confirmed by the human (4c).
- [x] Empty test suite runs green — now two real smoke tests, both passing.
- [x] A smoke test confirms `flask run` serves a placeholder page. **How verified:**
      not just the pytest-flask test client — a literal `flask run` process was
      started, `curl`'d for a real HTTP 200, and its log output inspected, in both
      the working copy and the independent clean-room copy.

**Skeleton built, following ADR-0003's module boundaries exactly:**
`sukoon/{models,services,routes,templates,static,jobs}/`, each services subpackage
(`notifications/providers`, `receipts`) present as an importable package.
`config.py` (environment-driven, no hardcoded secrets — Operating Rule 6),
`logging_config.py` (rotating file handler), `extensions.py` (stub, populated
Phase 1), `app.py` (factory, currently one placeholder route). `tests/{pure,integration}/`
per the same ADR. `ruff` clean, `pytest` green, coverage wired up.

**A gap found and closed while verifying, not left for Phase 1 to discover:**
`.gitignore` did not actually cover `logs/` or `.ruff_cache/` — both would have been
committable. Added both before anything was staged.

## 4c. STOP AND ASK — Phase 0 closing gate — CLOSED 2026-09-10

Per Development Specification Phase 0: *"Confirm the draft database schema before it
becomes the basis for Phase 1 migrations"* and *"Confirm the final module list (no
additions/removals) before coding begins."*

**Confirmed by the client, without amendment:**
1. The schema — [ADR-0016](adr/0016-consolidated-data-model.md). Accepted.
2. The module list — [ADR-0003](adr/0003-module-boundaries.md). Accepted.
3. The stack — [ADR-0001](adr/0001-technology-stack.md). Accepted.

**One follow-up question resolved during review, not requiring a fresh grill
session** (a display/behaviour detail, not a new design area): whether
`invoice_counter` resets yearly or counts continuously. **Resolved: resets on the
first sale of each calendar year**, matching the prototype's own numbering format.
Recorded as an addendum to ADR-0016.

**This gate is now closed.** Phase 1 may build its migration against ADR-0016.

## 4e. STOP AND ASK — Phase 1 closing gate — CLOSED 2026-09-10

**Confirmed by the client on 2026-09-10, without amendment:** the 15 models in
`sukoon/models/`, the initial migration generated from them, and the deliberate
implementation-level additions listed below (all recorded in ADR-0017 §5–6). The
schema is now frozen — any change is a new migration, never an edit to
`…_phase_1_initial_schema_per_adr_0016.py`.

---

*Original gate text, for the record:*

Per Development Specification Phase 1: *"Confirm the final field list per table
before this migration is treated as frozen — later changes must go through a new
migration, not an edit to this one."*

**What is being presented for sign-off:**

1. **The 15 models in `sukoon/models/`**, built field-for-field from
   [ADR-0016](adr/0016-consolidated-data-model.md). The initial migration
   (`migrations/versions/…_phase_1_initial_schema_per_adr_0016.py`) was
   autogenerated from them and verified to apply, roll back, and re-apply cleanly
   from an empty database.

2. **Deliberate additions beyond ADR-0016's literal schema block**, each an
   implementation detail rather than a design change, recorded in
   [ADR-0017](adr/0017-auth-implementation-parameters.md) §5–6:
   - `role_permission` gets a surrogate `id` PK; the real guarantee is a
     `UNIQUE(role, permission_id)`.
   - Named CHECK constraints implied by ADR-0016 prose but not written as blocks:
     `product.sell_price_paisa >= 0`, `product.cost_price_paisa IS NULL OR >= 0`,
     `length(trim(product.name)) > 0`, `length(trim(stock_movement.reason)) > 0`.
   - A constraint/index naming convention on `db.metadata` so Alembic can name and
     later alter constraints deterministically (SQLite needs this for batch ops).
   - `String` length caps on text columns (e.g. `product.name` 255). SQLite does
     not enforce them; they are documentation and carry forward to any future
     non-SQLite target.
   - Timestamp columns are timezone-aware UTC in Python; SQLite stores them naive
     and the auth code treats a naive value read back as UTC.

3. **No column in ADR-0016 was dropped, renamed, or retyped.** `invoice_counter`
   and `setting` are modelled but not yet used (Phase 3 / later).

**Until the human records approval here, Phase 2 does not begin.** After approval,
any schema change is a new migration, never an edit to this one.

## 4f. Phase 2 Definition of Done — SIGNED OFF 2026-09-10

Per Development Specification Phase 2. Phase 2 has **no STOP AND ASK gate**; this
section is the "present the DoD to the human before the next phase" step.
**The client reviewed and approved this DoD on 2026-09-10.** Phase 3 may begin.

| Checklist item | Status |
|---|---|
| Full CRUD for categories and products, covered by tests, including the edge cases | ✅ `test_inventory.py`, `test_stock_routes.py` — create/edit/delete (soft vs hard), search, provisional derive/clear, SKU generation + uniqueness |
| Barcode/QR assignment and lookup verified end-to-end | ✅ `test_barcodes.py` — assign, generate (`SK-` Code 128), resolver chain, price-override resolution, deactivation; duplicate rejected at service **and** DB level |
| Low-stock alert list verified against seeded data | ✅ `test_inventory.py::test_low_stock_list_fires_exactly_at_threshold`, `test_catalog_summary_counts`; boundary is `<=` |
| Negative-stock prevention under sale-triggered deduction | ✅ `test_stock_movements.py` — `InsufficientStockError`; the `movement_type='sale'` path shares the code, wired to the till in Phase 3 |
| Adjustment audit trail (who, when, reason, before/after) | ✅ every `stock_movement` row records all four; a blank reason is refused at the service and by a DB CHECK |
| A generated barcode decodes back to its code | ✅ `test_labels.py` — pattern + mod-103 checksum decode (true optical scan is Phase 8 manual) |

**Also verified:** `flask run` serves `/stock`, `/stock/bulk`, product detail, and the
adjust/barcode/label endpoints with no errors; a barcode typed into the Stock search
box resolves to its product (the "simulate a scan" check).

**Deferred out of Phase 2, with rationale:**
- **The Design System visual layer** (labelled stock bars, the Add Stock modal, htmx
  per-row swaps). Functional HTML now; the Tailwind pass is its own phase.
- **Scan-as-you-go at the till, provisional-create by a Cashier** — Phase 3, they
  belong with the till scan infrastructure (ADR-0011 §2).
- **Concurrent-write correctness** — Phase 3, with invoice-numbering.

**For the Phase 3 gate (added by ADR-0019):** confirm or split `catalog.manage` /
`stock.adjust`, and decide whether either needs step-up.

## 4g. STOP AND ASK — Phase 3 gate (discount + refund policy) — CLOSED 2026-09-11

Per Development Specification Phase 3: *"Confirm discount rules (max discount %, who
can apply it) and refund policy before this logic is locked in — both directly
affect the ledger and stock correctness."* Plus the ADR-0019 carry-over.

**Asked of the client and answered on 2026-09-11.** Full reasoning and the data
model are in [ADR-0020](adr/0020-phase-3-refund-and-discount-policy.md), Accepted.

1. **Discounts — none, confirmed.** v1 builds no discount mechanism (reaffirms
   ADR-0008 §6). `discount_paisa` / `line_discount_paisa` stay fixed at zero; a test
   asserts no code path can set them. Nothing new is built.
2. **Refund authority — Cashier initiates, Admin approves.** Refines ADR-0008 §4
   ("Admin only"). A Cashier may *start* a refund (`sale.refund_initiate`), creating
   a `pending_approval` row that moves no stock and no money. An Admin *approves* it
   with step-up (`sale.refund`). No unattended-Cashier path, no value cap. Both user
   ids are recorded on the refund.
3. **Refund mechanics — all four rules.** (a) The original invoice is required; a
   line can't be over-refunded. (b) Partial refunds allowed per line / per quantity;
   `manual_amount` loose lines are whole-line only and return exactly what was paid.
   (c) Refunded goods auto-restock via a `refund` stock movement on approval — with
   a per-line `restock` flag an Admin can untick for damaged returns (a flagged
   addition beyond the literal answer; default restocks). (d) Credit-sale refunds
   post a negative `credit_ledger_entry` and move no cash; cash/card sales refund
   from the drawer.
4. **`catalog.manage` / `stock.adjust` — stay coarse, Admin-only, no step-up.**
   Closes the ADR-0019 open item. A finer split / manager-role subset is declined
   for v1 (revisit when a third role exists).

**Consequences recorded:** Phase 3 carries a **new migration** (`refund` +
`refund_item` — first since the Phase 1 freeze) and a two-step refund workflow.
`sale.refund_initiate` added to the permission catalogue (Cashier + Admin).

**This gate is now closed.** Phase 3 build may proceed. (The Till *UI* still waits on
O-11, a design question, not a gate.)

## 4h. Phase 3 Definition of Done — SIGNED OFF 2026-09-11

**The client reviewed and approved the Phase 3 functional DoD on 2026-09-11 and
directed that the ADR-0022 visual pass (Phase 3.5) begin.** Phase 3 (POS &
Billing) is functionally complete.

Per Development Specification Phase 3. The STOP AND ASK gate (§4g) is already
closed; this was the "present the DoD before the next phase" step. **Functional
HTML only** — the Design System visual layer for these screens is
[ADR-0022](adr/0022-dedicated-visual-pass.md)'s Phase 3.5, now in progress.

| Checklist item | Status |
|---|---|
| A full sale journey (search/scan → cart → payment → invoice → receipt → stock update → saved transaction) | ✅ `test_till.py` drives scan → cart → checkout → Sale Complete; `test_sales.py::test_a_full_cash_sale_persists_one_consistent_transaction` asserts the invoice, subtotal/total, `sale_item` snapshots, stock deduction and movement rows in one go; `test_receipts.py` covers the receipt leg |
| Receipt output verified against a real or simulated ESC/POS printer | ✅ `test_receipts.py` — a `file` printer receives the exact ESC/POS bytes (`::test_a_working_printer_prints`), the byte stream carries the invoice + a paper-cut command, the 80 mm PDF renders. Real thermal hardware is the Phase 8 manual test |
| Refund flow independently tested end-to-end | ✅ `test_refunds.py` — 20 tests: initiate (Cashier) → pending, approve (Admin + step-up) → restock + ledger reversal + `sale.status` transition, reject, damaged-no-restock, over-refund block, mid-approval failure rolls back |

**Also verified (Required Tests, Development Spec Phase 3):**
- Concurrent-checkout race on invoice numbering — `test_invoice_concurrency.py`, 50 threads, no dupes/gaps.
- Cart edge cases — empty-cart checkout blocked (`test_till`, `test_sales`); discount-exceeding-total is **n/a**, no discount mechanism exists (ADR-0020).
- Transaction atomicity — `test_sales.py::test_a_failure_mid_sale_leaves_no_partial_state` (also asserts the invoice number is released).
- Printer-offline fallback — `test_receipts.py` (unreachable printer → sale completes, PDF offered).
- Refund reverses stock and ledger — `test_refunds.py`.

**Deferred out of Phase 3, with rationale:**
- **The Design System visual layer** for every Phase 1–3 screen → ADR-0022 Phase 3.5, in progress (§4i).
- **Session-loss-mid-sale cart survival** → a `draft_sale` table if it becomes real (§4b).
- **Credit-limit enforcement on a credit sale** → Phase 4 with the rest of Khata (ADR-0014).
- **The Khata customer picker** on the Till (raw ID for now) → Phase 4.
- **`quantity_source` values `usb_scale` / `scale_label`** → deferred behind the ADR-0005 seam until a scale exists (O-12).

## 4i. Phase 3.5 — Visual Pass tracker ([ADR-0022](adr/0022-dedicated-visual-pass.md))

**Toolchain (done, session 13):** `package.json` (build-time only — dev deps
`tailwindcss`, `alpinejs`, `htmx.org`, `@fontsource/inter`; `node_modules/`
gitignored), `tailwind.config.js`, `sukoon/static/css/input.css` +
`@layer components`, `scripts/build_css.sh` / `npm run build:css`. The compiled
`sukoon/static/css/tailwind.css` **is committed** (Dev Spec §5.1 — no Node in the
installer). Inter woff2 + Alpine + htmx vendored into `sukoon/static/`, served by
Flask, no CDN (Design System §10.1). `base.html` = the app shell.

**Rule:** this pass touches templates, `input.css`, and static assets only —
never routes or services — so the two-tier test suite stays green throughout.
(One narrow exception, session 13: `routes/auth.py` gained a render-context-only
change — passing the active-staff list and a greeting string to the login
template — no behaviour change, noted there rather than silently bent.) Any
intentional departure from a reference screenshot still goes in §4b.

**The htmx fragment-swap deferral is now closed (session 19).** It turned out
not to need a route change at all: every mutating Till form kept its existing
POST + redirect verbatim, and gained `hx-post` (same URL) + `hx-select="#till-body"`
+ `hx-target="#till-body"` + `hx-swap="outerHTML"`. htmx follows the server's
redirect itself (same as a browser would), receives the resulting full `/till/`
page, and `hx-select` lifts `#till-body` back out of it — so the view function
never learns or cares whether the request came from htmx. Zero coupling, zero
`HX-Request` branching, and the "templates only" rule for this pass held after
all. The interactive-verification concern was real, so it was met head-on rather
than waved off: `puppeteer-core` (dev dependency) drove a real headless Chrome
through add → stepper × 3 → remove and the loose-goods weight-entry path,
asserting zero full-page navigations and correct DOM state at each step.

| Screen (Design System figure) | State |
|---|---|
| `base.html` app shell — nav rail + top bar (§5) | ✅ session 13 |
| Login (Figure 1) | ✅ session 13 — radial wash, avatar row, greeting, Alpine reveal; ADR-0008 password deviation kept |
| Till (Figure 2) + Sale Complete (Figure 8) | ✅ session 14 — cart cards, sealed stepper, §4b loose row (Alpine segmented weight/amount toggle + live ≈ preview), payment pills, cash quick-amounts + live change preview, real O-9 countdown ring (Alpine, cancels on key/tap) |
| Stock list / detail / form / bulk / categories (Figures 3, 7) | ✅ session 16 — stat cards, labelled stock bar (reads `compute_stock_status`, never full at zero), a real Add Stock `<dialog>` modal with the segmented control + live preview |
| Refunds (find / sale / pending) — O-7 pixels | ✅ session 17 — established vocabulary (no reference screenshot exists), live per-line refund-amount preview |
| `placeholder.html` (landing) | ✅ session 18 — "Welcome back" + Till/Stock/Refunds tiles (authenticated), a plain sign-in prompt (anonymous); no reference screenshot exists |
| htmx fragment-swapping pass | ✅ session 19 — Till cart mutations swap `#till-body`; verified in a real browser via `puppeteer-core` |
| Design DoD side-by-side vs all 9 screenshots (Design System §13) | ✅ session 20 — see §4j; one open question for the client |

## 4j. Phase 3.5 — Design Definition of Done (Design System §13) — presented 2026-09-12

Per Design System §13: *"no phase that touches UI closes until all of the
following are true."* Nine checklist bullets, checked against real rendered
output (fresh screenshots + a rendered receipt PDF, not the templates read
cold), plus a screen-by-screen comparison against the reference screenshot
each has. Two real gaps were found and fixed in this same session, not just
logged for later.

### The nine bullets

1. **No technical/implementation terms on any cashier/customer screen** — ✅
   PASS. Grepped every template and every `flash()` string in `routes/` for
   database/API/HTTP/JSON/exception-shaped language; the only hits were Jinja
   variable names and SVG markup, never rendered text.
2. **Exactly one dominant focal point per screen** — ✅ PASS. Till: the Rs
   total (44px). Sale Complete: the checkmark, then the change figure. Stock:
   the table (stat cards are deliberately smaller/secondary). Login: the
   avatar row.
3. **Coral only for negative/urgent, Amber only for caution, never raw
   red/orange/yellow** — ✅ PASS. Grepped templates, `input.css`, and
   `tailwind.config.js` for any `red-*`/`orange-*`/`yellow-*` utility or raw
   hex — zero hits. Every negative state uses `coral`, every caution state
   uses `amber`.
4. **Every status indicator pairs colour with a text label** — ✅ PASS. Stock
   bar, refund status, provisional badge — all render the word, not just the
   tint.
5. **Every primary button ≥44×44px; the highest-frequency action is the
   largest control** — ⚠️ **found and fixed one real gap.** The Till's "Add"
   button and the Refunds "Find" button were a leftover ad-hoc small pill
   (~22px tall, no hover state) instead of the shared `.btn-ghost` component —
   switched both to `.btn-ghost` (≥44px, hover included). **One item left
   open for you, below:** the cart stepper's ± keys are 26×26px, matching the
   literal prototype's own stepper size (ADR-0006 ranks the prototype as the
   literal style source) — but that's under the Design System's own 44px
   floor. The two governing documents disagree with each other here; I didn't
   pick a side.
6. **Every interactive element has a visibly distinct default/hover/disabled
   state** — ✅ PASS (after the fix above). `.btn-primary`/`.btn-ghost`/`<a>`
   all carry `hover:` in their shared component definition, so every button
   built from them inherits it automatically; `.btn:disabled` is a distinct
   sunk/faint treatment, verified in the Till checkout button screenshot.
7. **Fonts and icons served locally; zero external requests** — ✅ PASS,
   verified by inspecting the actual shipped files, not assumed: grepped
   every template, `input.css`, the compiled `tailwind.css`, and both vendored
   JS files for `http(s)://`. The only two hits are inert — Tailwind's own
   license-comment banner and a string inside Alpine's unregistered-plugin
   *error message* (only prints to console if a missing plugin is invoked,
   never fetched). No live request leaves the page.
8. **Copy checked against §9** — ✅ PASS. Zero exclamation marks anywhere in
   templates. Every `flash()` message in every route read calmly and
   factually ("Stock updated.", "Too many attempts. Try again shortly.") —
   none blame the person. Empty states are full sentences ("Nothing in the
   cart yet — scan or search to add an item." — the Design System's own
   example, verbatim) not bare words.
9. **Side-by-side against the reference screenshot, deviations noted here** —
   see below.

### Side-by-side findings, by screen

**Login (Figure 1).** Close match after two small additions made this
session: the date line above the greeting, and a role label under each
avatar's name (both present in the reference, both missing before). The
reference's corner logo+store-name header bar and "Working normally, on this
device" status line were **not** added — the corner header would duplicate
the centred wordmark for no real gain, and fabricating a health-check line
we have no data for would be dishonest chrome (O-8 is deferred). Replaced my
own placeholder line ("· working offline-first", which was itself a stray
bit of implementation jargon) with a plain "Al-Rehman General Store". The
PIN-pad-to-password swap stays exactly as ADR-0008 already recorded.

**Till (Figure 2).** Structurally very close to the reference already — same
two-column layout, same stat treatment on the total, same stepper visual
language. No new deviations found beyond the already-recorded ones (loose-row
control, no Discounts line).

**Sale Complete (Figure 8).** Two differences, left as-is rather than
"fixed", because each has a reason: the reference's headline reads "All
done" where ours reads "Sale complete" — kept, because the Design System's
own body text calls this screen "Sale Complete" throughout and it's already
what the test suite encodes; and the reference shows a "Received / Change
due" two-column figure where we show only the change — kept, because the
Design System's own **written** spec for this screen says *"the checkmark,
headline, and change-due figure are the only things on screen"*, which is
what we built. Two governing documents (the screenshot and its own caption
text) disagree with each other; we followed the written spec.

**Stock list (Figure 3).** One real bug found and fixed already in session
16 (an out-of-stock item with no threshold showed a full bar) stays fixed.
One deliberate omission newly confirmed here: the reference repeats "Low" /
"Restock" as a badge next to the product name *and* in the stock-level
column; we show it once, in the stock-level column only, where the bar and
the words already carry it — showing it twice is the kind of redundant
"data slop" the design guidance itself warns against, not a gap.

**Add Stock modal (Figure 7).** The reference's quantity control is a
whole-number ± stepper; ours is a typed number field. Same reasoning as the
Till's loose-goods row (ADR-0004/0005) — a stock correction can be fractional
(a loose product's count is in kg, not whole units), and a ±1 stepper cannot
express that. Recorded as the same deviation family, not a new one.

**The printed receipt (Figure 9).** Rendered a real PDF and looked at it
directly rather than trusting the code. Found and fixed one real bug this
way: the footer line repeating the shop's contact details ran off the edge
of the 80 mm page for a contact string this long — thermal printers don't
wrap gracefully, they just cut it off. Added proper word-wrapping
(measuring actual string width, not guessing a character count) and used it
for both the header contact line and the new footer line. Also added, to
close two real gaps against the reference: a drawn logomark (a teal
rounded square with an amber dot — no image asset needed or available, so
drawn directly) above the shop name, and the footer repeating the shop's
contact so a customer checking the bottom of their receipt finds a number to
call. Left different on purpose: "Served by" (reference) vs "Cashier" (ours,
matches the rest of the app's own vocabulary); one line per item vs the
reference's inline "×N" (ours has to also carry a loose item's weight and
unit, which "×N" can't express cleanly).

**Refunds, the landing page.** No reference screenshot exists for either
(O-7's screen and the app's own landing page respectively) — built on the
established vocabulary per ADR-0006 rule 4, as already recorded when each
was built.

**Not yet built, correctly out of scope:** Khata (Figure 4, Phase 4),
Insights (Figure 5, Phase 6), Settings (Figure 6, not yet scheduled).

### The stepper-size question — RESOLVED 2026-09-12

The cart stepper (Till, §4b) and the Add Stock modal's own ± stepper are
26–42px, under the Design System's 44px minimum touch target, but pixel-exact
to the prototype's own stepper (which ADR-0006 makes the literal style
authority). **Client's call: keep the prototype-exact size, no change.**
Rationale recorded: this is a mouse/keyboard till on a regular PC, not
necessarily a touchscreen, so the 44px floor may not be the binding constraint
here, and a bigger control would crowd the cart row's dense layout. If the
shop later runs Sukoon on a touchscreen till, revisit this specific control.

**Phase 3.5 is now formally closed.** All nine Design DoD bullets pass (§4j
above), the one open question is resolved, and every screen in the §4i
tracker is built and reviewed. Phase 4 (Khata / credit customers) begins next.

## 4k. Phase 4 Definition of Done — checked 2026-09-14

Development Specification, Phase 4:

- [x] **Ledger reconciles to zero across a full scripted scenario (sales + partial + full
  payments).** `test_khata::test_ledger_balance_is_correct_across_mixed_sales_and_payments`
  asserts the cached balance equals the ledger sum after every step and ends at zero;
  `::test_overpayment_is_explicit_credit_not_a_silent_negative` and
  `::test_a_credit_refund_goes_through_the_same_ledger_writer` reconcile after credit
  and refunds too.
- [x] **Statement output matches an expected fixture for a known scenario.**
  `test_statements::test_statement_matches_the_hand_written_fixture` — two month
  fixtures in `tests/fixtures/`, **written by hand from the scenario before the code was
  run against them**, including a purchase at 01:00 Pakistan time on 1 October (still
  30 September in UTC), a refund, and an overpayment ending in credit. Both matched on
  the first run.
- [x] **Required tests:** mixed-sequence balance maths (above); deletion blocked with
  an outstanding balance (`test_a_customer_who_owes_cannot_be_removed`, plus in credit);
  overpayment is explicit credit (above, and on screen — `test_recording_a_payment_and_an_overpayment_through_the_screen` asserts "Rs 400 in credit" and no "Rs -").
- [x] **Manually verify one statement export against hand-calculated values.** The
  browser check downloaded Haji Muhammad Usman's all-time PDF, rendered it, and it was
  read line by line: purchases 7,080 + 4,720 + 2,950 = Rs 14,750; payments 3,000 +
  2,000 + 10,000 = Rs 15,000; closing Rs 250 in credit.
- [x] **Credit-management suite green:** 363 tests total, ruff clean, coverage 95%
  (Khata routes 97%, service 98%, ledger 98%, statements 96%).

**Real browser (Chrome, throwaway database, 12 checks):** Khata in the rail for a
cashier; tab counts All 4 / Owing 2 / Settled 1 / In credit 1; "30 days overdue" in
the list; credit never shown negative; detail totals; an overpayment asks first and
lands as credit; at the till a search-and-choose swaps in the customer with no reload
and keeps Khata selected (and Complete is disabled until someone is chosen); Rs 30 over
the limit shows the approval box; the cashier alone is refused by name and amount; an
Admin's name and password at the counter approves it; the statement PDF downloads.
One run timed out: the request log showed the script clicked a search result
milliseconds after it appeared, before htmx wired it — the click never reached the
server. Script given a human-paced wait; a clean rerun passed all 12.

**Design (Design System §13), against Figure 4:** found and fixed two real defects on
the screenshot — right-aligned number columns under left-aligned headings (the
table heading rule beat `text-right`; **the same bug as Stock's Price column** from the
developer's walkthrough, fixed once in the shared style, with a stylesheet test), and
"Farooq & Sons" showing initials "F&". Departures from the mock are in §4b.

**Not in Phase 4, by the spec's own plan:** anything WhatsApp (neutral notice to an
unconfirmed number, overdue reminders, monthly statement sending) — Phase 5.

## 4l. Phase 5 Definition of Done — CLOSED 2026-09-15 (real send deferred to O-23)

Development Specification, Phase 5:

- [x] **Step 1 — grill-with-docs, ADRs before code.** Session 25: ADR-0027…0033, Accepted.
- [x] **Step 2 — provider adapter interface.** `providers/base.py` (`Provider`,
  `FakeProvider`), `providers/meta.py` behind it; nothing else imports the Meta adapter.
- [x] **Step 3 — async queue a credit sale enqueues into.** `queue.py`; hooks run after the
  sale/payment commits, through `safely`.
- [x] **Step 4 — capped, backed-off retries and a visible failure log.** ADR-0029's policy;
  the Messages screen log with Retry now / Send again.
- [x] **Step 5 — monthly statement generation job.** 09:00 on the 1st + start-up catch-up
  to the 8th (ADR-0031), sent with the A4 PDF.
- [x] **Required: mocked-provider success, failure, retry cap.**
  `test_notifications::test_ok_sends_the_exact_wording_to_the_customer`,
  `::test_retryable_backs_off_then_fails_after_five_and_is_shown`, `::test_permanent_abandons_on_the_first_attempt`,
  `::test_account_broken_pauses_the_queue_then_a_good_check_resumes_it`, `::test_no_connection_uses_no_attempt_and_gives_up_at_the_age_limit`.
- [x] **Required: a sale completes with the provider disabled/unreachable — the hard gate.**
  `::test_a_sale_completes_even_when_queueing_blows_up`,
  `::test_a_sale_completes_with_the_provider_down_in_every_way`; and in the browser run the
  credit sale completed in 0.9 s while the message went out ~15 s later from the worker.
- [x] **Required: duplicate-send prevention.** Dedupe keys
  (`::test_a_credit_sale_queues_one_notice_with_a_count_never_names`,
  `::test_a_manual_reminder_obeys_the_same_rules_and_cannot_double`) and four racing workers
  (`test_notification_concurrency::test_four_workers_send_every_message_exactly_once`,
  `::test_racing_workers_never_pass_the_daily_cap`) — repeated 10/10.
- [x] **Required: month-boundary/timezone test for statements.**
  `::test_statement_window_is_9am_on_the_1st_to_9am_on_the_8th_shop_time` (08:59 vs 09:00
  Pakistan time) plus Phase 4's `test_statements` boundary fixture.
- [x] **Retry and failure logging verified against the ADR's capped policy.** As above;
  pure policy tests pin the exact delays and limits.
- [x] **ADR for provider adapter and templates exists and is Accepted.** ADR-0027, 0030, 0032.
- [ ] **Manually trigger one real send and confirm delivery and logging.** **Not possible yet:**
  no Meta account exists. Everything up to the HTTP call is proven against a local Graph API
  stub (`test_meta_provider.py`), and a real send is O-23's trigger.

**Suite:** 475 tests, ruff clean, coverage 95% (policy/templates 100%, queue 93%, Meta
adapter 95%). **Real browser, real scheduler (fake provider, throwaway DB, 11 checks):** the
Messages screen refuses to switch on without key and reply-to number; the key is saved and
never shown; a test send reports its outcome; switching on shows "1 of 200 sent today"; the
Khata tick starts unticked; a credit sale completes in 0.9 s; the Khata shows "Credit sale
waiting to send"; **the background worker inside `python -m sukoon.run` sent it unaided**
and the line became "Last WhatsApp update: credit sale, sent…"; no Send reminder for a
cashier; the log shows both messages sent.

**🛑 STOP AND ASK — before closing Phase 5 — CLOSED 2026-09-15.** The gate's content
(provider, wording, retry limits) was confirmed in the grill (session 25). Asked whether to
close with no real send possible yet, **the client chose to close Phase 5 now, with the first
real send tracked under O-23** — rather than hold it open, or test it themselves first.

## 4m. Phase 6 Definition of Done — checked 2026-09-15

Development Specification, Phase 6 (no STOP AND ASK gate):

- [x] **Step 1 — sales, inventory, low-stock, outstanding-credit, basic profit/loss reports.**
  `services/reporting_service.py`: Sales, Estimated profit, Stock value, Low stock,
  Outstanding credit.
- [x] **Step 2 — dashboard summary.** Insights (Figure 6): sales with comparison, credit
  outstanding, estimated profit, busiest hours / sales by day, sales by category, recent sales.
- [x] **Step 3 — date-range filters, CSV/PDF export.** Presets + custom dates; every report
  exports CSV and PDF from the same document as the screen.
- [x] **Every report verified against known seeded data with hand-checkable totals.**
  `test_reporting.py` — one scenario written out by hand in its docstring **before running**:
  gross Rs 4,585, refunds Rs 880, net Rs 3,705, estimated cost Rs 3,030, profit Rs 435, margin
  12.6%, coverage 93.5%, per-category profit summing to Rs 435, stock value Rs 11,970, low / out /
  never-counted split, credit oldest-overdue. Two expectations in the first run were **my
  arithmetic slips, not the app** (days overdue 6 → 5; paisa costs that the app rightly refuses)
  and are recorded in the test.
- [x] **Export verified to open and match on-screen figures.** CSV parsed back
  (`test_csv_totals_equal_the_screen_totals`, `test_reports_routes::test_exports_match_the_screen`);
  PDFs rendered to images and read: the sales PDF's net Rs 140,605 equals the screen's.
- [x] **Required: empty ranges render cleanly.** `test_an_empty_period_is_calm_not_an_error`,
  `test_reports_routes::test_an_empty_shop_renders_calmly`.
- [x] **Required: date/timezone boundaries.** A sale at 00:30 Pakistan time (19:30 UTC the day
  before) lands on the shop's new day (`test_a_sale_at_half_past_midnight_belongs_to_the_shops_new_day`);
  Monday-start weeks and month ends in shop time (`test_presets_are_shop_time_calendar_ranges_with_monday_weeks`).
- [x] **Required: performance on thousands of transactions.** 10,000 seeded sales: sales report
  0.19 s, profit 0.04 s, busiest hours 0.07 s, under a 1 s budget. **It first measured 3.6 s**:
  shop-time conversion read the timezone setting from the database once per sale — fixed by
  resolving the zone once per report.
- [x] **Manual spot-check against a tally.** The scenario above is the tally; the SQL cost
  rounding is additionally checked against `money.line_total_for_quantity` at .5 boundaries.

**Visual check (throwaway database, a seeded 71-sale day):** Insights matches Figure 6's layout;
found and fixed on the screenshots — times with a leading zero ("09:56 PM"; now a shared
Windows-safe `shop_clock`), a left-aligned Margin column, **"(ADR-0011)" / "(ADR-0025)" in
report notes shown to the owner** (removed, with a test that no report says "ADR" or "paisa"),
and in the PDF, headings misaligned over number columns and cut off ("WITH KNOWN…") —
now aligned per column and wrapped.

**Suite:** 497 tests, ruff clean, coverage 95% (reporting service 96%, routes 93%).

## 4o. STOP AND ASK — Phase 7 closing gate — CLOSED 2026-09-18

**Approved by the client 2026-09-18: "go live tomorrow" (2026-09-19).** Phase 7 is closed. The
approval was given with these five things named as unproven, not glossed:

1. **Receipt printing has never met a printer** (O-25). Written to ADR-0039 and untested on
   hardware; PDF receipts are the fallback and no sale waits for a printer.
2. **Phase 8 — integration testing and the client's acceptance testing — is skipped** (O-27, the
   client's earlier decision). The shop is the first real test.
3. **The clean-machine install test ran on a machine that had once held developer tools**, not a
   virgin Windows (ADR-0038 §2's weaker option, with its two mitigations run).
4. **WhatsApp stays off** until the owner's Meta account exists and one real message is confirmed
   (O-23).
5. **Offsite backup began today**, so the first day's protection is at most fifteen minutes old.

**Two obligations the client accepted at the same time:**
- **Two Admin accounts at install.** With one, a forgotten password locks the shop out of its own
  prices, refunds and reports, and only a developer editing the database can undo it (ADR-0040).
- **The recovery sheet is printed and kept away from the shop.** Without it, a Windows reinstall
  leaves the offsite backups unopenable by anyone (ADR-0041).

**What the gate was shown:** the Phase 7 DoD table in §4n — install, reboot, upgrade, uninstall,
reinstall, clean machine, offline sale (`INV-2026-0015`), restore drill, and the client's own
end-to-end proof of offsite backup against their Cloudflare bucket. 654 tests on Linux, 653 and one
skip on Windows, ruff clean.

## 4n. Phase 7 Definition of Done — checked 2026-09-18

The Development Specification's Phase 7 required tests, each with what was actually run. Everything
below happened on the Windows 11 VM against the packaged program, not against the source tree.

| Required | Evidence |
|---|---|
| Fresh install on a clean Windows with no developer tools | Python, pip and Git uninstalled and the source tree moved aside so nothing could lean on its virtual environment; the installer alone produced a working Sukoon: setup script exit 0, HTTP 200, sign-in page, running as `SukoonService`, favicon served from the bundle. **Weaker than a virgin Windows (ADR-0038 §2) — the machine had once held the tools** |
| Uninstall preserves the database | Data folder and 16 backups kept; program files, boot task, account and firewall rule removed. The first run left `sukoon-server.exe` behind (a file-handle race); fixed and retested |
| Upgrade-install keeps data | Ran repeatedly through the day. The account's password, the task, the WhatsApp key and the session key came through **byte-for-byte unchanged**; the owner could still sign in; `sukoon.db` inherits the right permissions |
| Auto-start after a reboot | Rebooted with **nobody signed in**: serving 21 s after Windows started, as `SukoonService`, and reachable **from another machine over the network** |
| Full offline smoke test, networking disabled | Adapter disabled: Till, Stock, Khata, Insights, Reports, Settings and Refunds all HTTP 200, and **a real sale completed — INV-2026-0015**. The offsite backup failed gracefully with a plain message |
| Backup restore, tested as a drill | Local restore rehearsed: change made, restored in ~11 s, change gone, owner signs in, and the pre-restore database kept so the restore itself can be undone. **Offsite** proven separately by the client against their own Cloudflare bucket (uploaded, retrieved, decrypted, 9 sales read) |
| The LAN address doesn't silently change | Settings shows the machine's own address; ADR-0038 §10 fixes it by router reservation, with a Windows fixed address as a supported fallback |
| A locked or unexpectedly closed database recovers | WAL plus the online-backup API; the snapshot test proves recent sales sitting in the write-ahead log are included, where a plain file copy loses them |

**Not done, and why:**
- **Receipt printing on the shop's hardware (O-25).** Written to ADR-0039 and untested against a
  printer; PDF receipts are the fallback and a sale never waits for a printer.
- **Phase 8 (integration testing and the client's acceptance testing).** Skipped by the client's
  decision to go live on 2026-09-19 (O-27); the shop is the first real test.
- **A virgin Windows for the install test.** ADR-0038 §2's weaker option, with its mitigations run.

## 5. Edge case and test matrix

Every case below must have a passing automated test before its owning phase can
close. Hardware-in-loop items are marked and take a recorded manual test instead.
This list grows as new cases are found.

### Inventory (Phase 2)
- [x] Stock cannot go negative — `test_stock_movements::test_stock_out_cannot_drive_stock_negative`
      (the `movement_type='sale'` path shares this code; wired to the till in Phase 3)
- [x] Duplicate barcode/QR assignment is rejected at the database level
      — `test_barcodes::test_duplicate_barcode_is_rejected_at_the_database_level`
- [x] Every manual stock adjustment requires a reason and logs who and when
      — `test_stock_movements::test_stock_in_adds_and_records_before_after`, `::test_every_adjustment_requires_a_reason`
- [x] Concurrent stock updates from two terminals in the same second resolve without lost updates
      — `tests/integration/test_invoice_concurrency.py::test_concurrent_sales_of_one_product_do_not_lose_a_stock_update`
      (30 concurrent sales of one item, on-disk WAL). `apply_stock_movement`'s in/out/sale/refund path is now a single guarded relative `UPDATE … RETURNING`, not a read-then-write. **`correction` still writes an absolute level** — acceptable for a rare manual recount, noted for later.
- [x] Deleting a product with history is a soft delete, not a hard delete
      — `test_inventory::test_delete_with_movement_history_is_a_soft_delete` (+ hard-delete when no history)
- [x] Low-stock alert fires exactly at the configured threshold boundary
      — `test_inventory::test_low_stock_list_fires_exactly_at_threshold`, `test_inventory_pure::test_stock_status_boundary`
- [x] A loose product sells 0.75 kg and stock drops by exactly 750 milli-units
      — `test_stock_movements::test_loose_product_sells_fractional_and_drops_by_exact_milli`
- [x] A sealed-pack product cannot be sold fractionally — rejected server-side
      — `test_stock_movements::test_sealed_pack_cannot_take_a_fractional_quantity`
- [x] Stock displays as `1.5 kg` and `42 bags` from the same underlying column
      — `test_stock_routes::test_stock_list_formats_quantity_from_the_shared_column`
- [x] A quantity of zero is rejected — `test_stock_movements::test_zero_quantity_is_rejected`
      (the till's own zero-guard for both product kinds is Phase 3)

### Weighed-item entry (Phase 3)
- [x] Entering a weight produces the correct line total for a loose product
      — `tests/pure/test_pricing.py::test_weight_produces_the_correct_line_total`
- [x] Entering an amount produces the correct weight for a loose product
      — `test_pricing::test_amount_produces_the_correct_weight`
- [x] The two entry modes agree within the settled rounding rule
      — `test_pricing::test_the_two_modes_agree_within_the_rounding_rule`
- [x] `quantity_source` is recorded correctly (stepper / manual_weight / manual_amount)
      — `tests/integration/test_sales.py` (`::test_by_amount_line_stores_the_typed_amount_and_the_source` + the stepper/weight paths in `::test_a_full_cash_sale...`)
- [x] An unrecognised scanned code returns a calm not-found result, not an exception
      — `test_till::test_an_unknown_code_is_reported_not_added` (the Till shows "Nothing matched …"), `test_barcodes::test_unknown_code_returns_none_not_an_exception`
- [x] A sealed-pack product offers no amount-entry mode
      — `test_sales::test_a_sealed_pack_cannot_be_sold_by_amount` (service); the Till only renders weight/amount inputs for `allows_fractional` lines

### Money and rounding (Phase 3)
- [x] `round_paisa_to_rupee` correct at 0, 1, 49, 50, 51, 99, 100, 149, 150
      — `tests/pure/test_money.py::test_round_paisa_to_rupee_boundaries`
- [x] The same function is symmetric for negative values (refunds mirror sales)
      — `test_money::test_round_is_symmetric_about_zero`, `::test_line_total_is_symmetric_for_a_refund`
- [x] A receipt's printed line totals sum exactly to its printed subtotal
      — `receipt_body` prints each `sale_item.line_total_paisa` and the `sale.subtotal_paisa`,
      both already whole-rupee, and the subtotal is the sum of the lines by construction
      (`test_pricing::test_cart_subtotal_sums_already_rounded_lines`, `test_receipts`)
- [x] Every persisted money column holds a multiple of 100 paisa
      — `test_sales::test_persisted_money_columns_are_whole_rupees`, `test_pricing::test_every_line_total_is_a_whole_rupee`
- [x] A typed amount that is not a whole rupee is rejected at input
      — `test_sales::test_a_typed_amount_that_is_not_a_whole_rupee_is_refused`
- [x] An amount-entry line stores exactly the amount typed, not a recomputed value
      — `test_sales::test_by_amount_line_stores_the_typed_amount_and_the_source`, `test_pricing::test_manual_amount_line_stores_exactly_what_was_typed`
- [x] A refund of an amount-entry line returns exactly what the customer paid
      — `test_refunds::test_a_by_amount_line_is_whole_or_nothing` (refunds `line_total_paisa`, the typed Rs 200 — not a recomputed figure), `::test_line_totals_mirror_the_sale`

### Authentication and access control (Phase 1)
- [x] A Cashier session hitting every Admin-only route receives 403, not a redirect
      — `tests/integration/test_auth.py::test_cashier_hitting_admin_route_gets_403_not_a_redirect`
- [x] Authorisation is denied when a permission code is absent, even for role `admin`
      — `::test_permission_check_is_by_code_not_role_name`
- [x] Repeated failed logins lock the account, and the lock expires correctly
      — `::test_lockout_after_five_failures_then_rejects_correct_password`, `::test_lockout_expires`
- [x] A destructive action without a fresh step-up re-entry is refused
      — `test_refunds::test_admin_approve_needs_a_valid_step_up_password` (wrong / missing password → 403),
      `test_stock_routes::test_sell_price_change_requires_step_up`
- [x] A step-up entry authorises exactly one action and does not persist in the session
      — `require_step_up` reads `request.form` and holds no session state (guards.py); each refund
      approval re-prompts (`test_refunds`, `templates/refunds/pending.html`)
- [x] No code path anywhere can set a non-zero discount in v1
      — `record_sale` writes `discount_paisa=0` / `line_discount_paisa=0` unconditionally; the Till
      and refund forms have no discount field; `test_pricing`/`test_sales` assert whole-rupee totals
- [ ] Session expiry mid-sale does not lose the cart *(the cart now exists but lives in the
      signed session — it does NOT survive session loss. Deferred: a `draft_sale` table is the
      fix if this becomes a real complaint. §4b Phase 3 UI deviations.)*

### Barcodes and relabelling (Phase 2)
- [x] Two barcodes on one product both resolve to it, at their respective prices
      — `test_barcodes::test_two_barcodes_resolve_to_one_product_at_their_own_prices`
- [x] Selling via an override barcode deducts stock from the single shared count
      — the Till carries `product_barcode_id` + the effective price onto the `CartLine`;
      `record_sale` snapshots both and deducts the one `product.stock_quantity_milli`
      (`test_till::test_a_barcode_resolves_to_its_product` + `test_sales`)
- [x] A barcode is unique across the entire catalog, enforced at database level
      — `test_barcodes::test_duplicate_barcode_is_rejected_at_the_database_level` (+ service-level)
- [x] Deactivating a barcode stops it resolving — `test_barcodes::test_deactivating_a_barcode_stops_it_resolving`
      (row is never deleted, so historical lines are unaffected — ADR-0009)
- [x] A product's normal price is unaffected by an override barcode existing
      — `test_barcodes::test_two_barcodes_resolve_to_one_product_at_their_own_prices`
- [x] Creating an override barcode without step-up authentication is refused
      — `test_stock_routes::test_price_override_barcode_requires_step_up`
- [x] `sale_item.product_barcode_id` records which label produced the price
      — `record_sale` copies `CartLine.product_barcode_id` onto the `sale_item`; the Till sets it
      from the barcode resolver (`test_till::test_a_barcode_resolves_to_its_product`)
- [x] A generated barcode image decodes back to the code it was generated from
      — `test_labels::test_generated_barcode_pattern_decodes_back_to_the_code` (pattern + checksum;
      true optical scan is a Phase 8 manual test)
- [x] A label sheet PDF renders the expected number of labels per page
      — `test_labels::test_label_sheet_page_count_follows_geometry`
- [x] Sheet geometry is configurable without a code change
      — `test_stock_routes::test_label_geometry_is_configurable_via_settings`
- [x] A product with no barcode can be assigned a generated one and then resolves
      — `test_barcodes::test_generated_barcode_has_sk_prefix_and_resolves` (till scan is Phase 3)

### Catalog onboarding (Phase 2)
- [x] Bulk entry commits a row — `test_stock_routes::test_bulk_entry_commits_a_row`
      (returns to the scan field; the htmx per-row focus polish is the deferred visual pass)
- [x] Scanning an existing code in bulk entry jumps to it rather than duplicating
      — `test_stock_routes::test_bulk_entry_existing_code_jumps_to_product_not_duplicate`
- [x] An unknown barcode at the till offers inline creation and the sale then completes
      — `test_till::test_an_unknown_code_offers_provisional_creation`, `::test_cashier_creates_a_provisional_product_at_the_till`
- [x] A product created at the till is flagged provisional
      — `test_till::test_cashier_creates_a_provisional_product_at_the_till` (name + price only → `is_provisional`, appears in "Needs completing", `created_by` = the Cashier)
- [x] Provisional products appear in the "Needs completing" filter
      — `test_inventory::test_provisional_products_appear_in_needs_completing_filter`, `test_stock_routes::test_list_needs_completing_filter`
- [ ] Margin reporting excludes provisional products rather than assuming zero cost *(Phase 6)*
- [x] Completing a provisional product clears the flag
      — `test_inventory::test_completing_a_provisional_product_clears_the_flag`
- [x] A Cashier cannot edit an existing product's price, only create a provisional one
      — `test_stock_routes::test_cashier_is_forbidden_from_every_management_route` (provisional-create is Phase 3)

### Product field requirements (Phase 1)
- [x] A product cannot be created with a null or empty name
      — `tests/integration/test_models.py::test_product_requires_a_non_blank_name`
- [x] A product cannot be created with a null selling price
      — `::test_product_requires_a_sell_price` (and `::test_negative_sell_price_is_rejected`)
- [x] A product with a null cost price is accepted and flagged provisional
      — `test_inventory::test_product_missing_tier_c_is_provisional`, `test_inventory_pure::test_provisional_when_any_tier_c_field_missing`
- [x] A product with no barcode is accepted and is **not** flagged provisional
      — `test_inventory::test_barcodeless_product_is_not_provisional`
- [x] Two products may both have a null SKU; two may not share a non-null SKU
      — `::test_two_products_may_both_have_null_sku`, `::test_duplicate_non_null_sku_is_rejected`
      (note: SKUs are now auto-generated per ADR-0018, so a null SKU is rare in practice)
- [ ] Margin reporting reports unknown-cost products as unknown, never as zero cost *(Phase 6)*

### Customer phone identity (Phase 4)
- [x] All four spellings of one number normalise to the same canonical form
      — `tests/pure/test_phone.py::test_every_spelling_of_one_mobile_is_the_same_number` (nine spellings)
- [x] An unparseable number is rejected or stored null, never guessed
      — `test_phone::test_unreadable_numbers_are_none_never_guessed`, `test_khata::test_an_unreadable_number_is_refused_not_guessed`
- [x] Saving a customer with an existing normalised number prompts for confirmation
      — `test_khata::test_a_duplicate_number_asks_first_then_is_allowed`, `test_khata_routes::test_the_form_asks_before_a_duplicate_number`
- [x] Two customers may share a number once confirmed — same tests
- [x] An unverified number receives the neutral notice and never an amount (ticked, ADR-0028)
      — `test_notifications::test_ticked_unconfirmed_gets_one_account_notice_and_no_money_messages`
- [x] A verified number receives full notifications (ticked) — `test_notification_policy::test_money_messages_need_a_confirmed_number`
- [x] A customer with no phone number can still hold a Khata and be sold to
      — `test_khata::test_a_customer_with_no_phone_can_hold_a_khata_and_buy`
- [x] Verification records who confirmed it, when, and by which method
      — `test_khata::test_verification_records_who_when_and_how`, `test_khata_routes::test_confirming_a_number_later`

### Credit limit enforcement (Phase 4)
- [x] A credit sale that would stay within the limit succeeds normally for a Cashier
      — `test_khata::test_a_sale_within_the_limit_succeeds_for_a_cashier`
- [x] A credit sale that would exceed the limit is blocked for a Cashier
      — `test_khata::test_a_sale_past_the_limit_is_blocked_and_nothing_is_written`, `test_khata_routes::test_over_limit_is_blocked_at_the_till_for_a_cashier`
- [x] The same sale succeeds for an Admin only after step-up re-authentication
      — `test_khata_routes::test_an_admin_at_the_counter_approves_and_both_are_recorded`, `::test_a_wrong_admin_password_is_refused_and_counted`, `::test_a_cashier_cannot_approve_their_own_over_limit_sale`
- [x] An override records both the authorising Admin and the ringing Cashier distinctly
      — `test_khata::test_an_admin_override_records_both_people`
- [x] A customer with a null credit limit is never blocked
      — `test_ledger::test_a_null_limit_is_never_enforced`, `test_khata::test_a_null_limit_is_never_blocked`
- [x] The check compares balance after the prospective sale, not before it
      — `test_ledger::test_the_check_is_after_the_sale_not_before`, `::test_landing_exactly_on_the_limit_is_allowed_one_paisa_past_is_not`

### Credit terms and overdue tracking (Phase 4)
- [x] A customer past their credit terms with an outstanding balance is flagged
      — `test_ledger::test_aged_from_the_first_credit_sale_when_no_payment_yet`; on screen in the browser check ("30 days overdue")
- [x] A customer with a null `credit_terms_days` is never flagged, regardless of balance
      — `test_ledger::test_null_terms_are_never_overdue`
- [x] A fully paid customer, even if once overdue, is not flagged
      — `test_ledger::test_a_fully_paid_customer_is_not_overdue_even_if_once_overdue`
- [x] A customer with a balance and no payment yet is aged from their first credit sale — as above
- [x] A payment resets the reference date to that payment's own timestamp
      — `test_ledger::test_a_payment_resets_the_clock_to_its_own_date`
- [x] A refund does not reset the reference date, even though it reduces the balance
      — `test_ledger::test_refunds_and_adjustments_do_not_reset_the_clock`
- [x] An adjustment does not reset the reference date, even though it changes the balance — same test
- [x] `days_overdue` matches a hand-calculated value for a known fixture
      — `test_ledger::test_aged_from_the_first_credit_sale_when_no_payment_yet` (60 days, 30-day terms → 30)
- [x] An overdue reminder goes only to a verified number; an unverified one gets nothing — same policy test, and `::test_reminder_block_explains_why_not`
- [x] The overdue sweep completes normally when the WhatsApp provider is unreachable
      — the sweep only queues (no provider call); `test_scheduler::test_a_failing_job_is_logged_not_raised`

### POS / Billing (Phase 3)
- [n/a] Discount cannot exceed the item or cart total — no discount mechanism exists in v1 (ADR-0008 / ADR-0020); `record_sale` has no path that sets a non-zero discount
- [x] Checkout is blocked on an empty cart
      — `test_sales::test_checkout_is_blocked_on_an_empty_cart` (service), `test_till::test_an_empty_cart_cannot_be_checked_out` (route)
- [x] Invoice numbering has no duplicates and no gaps under concurrent checkouts
      — `tests/integration/test_invoice_concurrency.py::test_concurrent_claims_have_no_duplicates_and_no_gaps` (50 threads, on-disk WAL)
- [x] A sale and its inventory deduction commit atomically; a crash mid-sale leaves no partial state
      — `test_sales::test_a_failure_mid_sale_leaves_no_partial_state` (also asserts the briefly-claimed invoice number is released)
- [x] A printer being offline degrades to PDF and never blocks completing the sale
      — `test_receipts::test_an_unreachable_network_printer_falls_back_to_pdf`,
      `::test_checkout_completes_and_offers_a_pdf_when_no_printer`,
      `::test_issue_receipt_never_raises` (`issue_receipt` runs *after* the sale commits and cannot raise)
- [x] Refunds correctly reverse both the ledger (if credit) and the inventory count
      — `test_refunds::test_a_credit_sale_refund_reverses_the_ledger_and_moves_no_cash`,
      `::test_approving_restocks_and_completes_the_status_transition`,
      `::test_a_damaged_line_is_not_restocked`, `::test_a_failure_during_approval_leaves_the_refund_pending`

### Till terminal identity (Phase 3 addendum — ADR-0023)
- [x] A fresh browser with no `sukoon_terminal` cookie sees the naming prompt on the Till
      — `test_till::test_a_fresh_till_is_asked_to_name_itself`
- [x] Naming a till sets the cookie and the prompt does not reappear
      — `test_till::test_naming_a_till_sets_a_cookie_and_stops_asking`
- [x] A sale rung up after naming carries that `terminal_label`; before naming it stays NULL
      — `test_till::test_a_sale_rung_up_after_naming_carries_the_terminal_label`, `::test_a_sale_before_naming_has_no_terminal_label`
- [x] Renaming a till changes future sales, not past ones
      — `test_till::test_renaming_a_till_only_affects_future_sales`
- [x] A blank label does not overwrite an existing name
      — `test_till::test_a_blank_label_does_not_overwrite_an_existing_name`
- [x] The receipt (ESC/POS bytes and the PDF) shows the till's name when the sale carries one
      — `test_receipts::test_the_till_name_appears_when_the_sale_carries_one`

### Credit customers / Khata (Phase 4)
- [x] Ledger balance maths is correct across mixed sequences of sales and partial payments
      — `test_khata::test_ledger_balance_is_correct_across_mixed_sales_and_payments`
- [x] A customer with an outstanding balance cannot be deleted
      — `test_khata::test_a_customer_who_owes_cannot_be_removed`, `::test_a_customer_in_credit_cannot_be_removed_either`
- [x] Duplicate customers sharing a phone number are prevented or flagged (see O-4) — flagged, ADR-0013; tests above
- [x] Overpayment produces an explicit credit balance, not a silent or confusing negative
      — `test_khata::test_overpayment_is_explicit_credit_not_a_silent_negative`, `test_ledger::test_a_negative_balance_is_described_as_credit_never_negative`

### WhatsApp notifications (Phase 5)
- [x] Provider timeout or outage never blocks or delays sale completion
      — `test_notifications::test_a_sale_completes_with_the_provider_down_in_every_way`, `::test_a_sale_completes_even_when_queueing_blows_up`; `test_meta_provider::test_a_timeout_before_any_response_is_no_connection`
- [x] Failed sends retry with capped, backed-off attempts, then land in a visible failure log
      — `test_notification_policy::test_retryable_backs_off_then_fails_after_five`, `test_notifications::test_retryable_backs_off_then_fails_after_five_and_is_shown`, `test_messages_routes::test_retry_and_send_again_from_the_log`
- [x] No duplicate notification is sent for the same event
      — dedupe keys and `test_notification_concurrency` (four racing workers, exactly once)
- [x] Missing or invalid phone number is handled gracefully, with the sale still completing
      — `test_notification_policy::test_archived_or_numberless_customers_get_nothing`; a number WhatsApp rejects is `PERMANENT` → abandoned (`test_notifications::test_permanent_abandons_on_the_first_attempt`); sales never wait on sending
- [x] Monthly statement generation is correct across month and timezone boundaries
      — `test_notifications::test_statement_window_is_9am_on_the_1st_to_9am_on_the_8th_shop_time`, `::test_catch_up_until_the_8th_then_the_month_is_skipped`, Phase 4 `test_statements`

### Barcode / QR (Phase 2)
- [x] Scanning an unregistered code gives a clear "not found" result, not a crash
      — `test_barcodes::test_unknown_code_returns_none_not_an_exception` (`resolve_barcode` returns `None`)
- [ ] Scanner input cannot leak into the wrong form field *(Phase 3 — a till/focus concern;
      the keyboard-wedge behaviour matters where the scan field must always hold focus)*
- [x] Two products cannot share the same code
      — `test_barcodes::test_duplicate_barcode_is_rejected_by_the_service` (+ DB-level)

### Auth (Phase 1)
- [ ] Session expiry is handled without data loss mid-sale *(Phase 3 — no cart yet)*
- [x] A cashier hitting an admin-only route gets a server-side 403, not just a hidden button
      — `tests/integration/test_auth.py`, plus `tests/pure/test_module_boundaries.py`
      mechanically enforces ADR-0003 §1 (`services/` never imports Flask)

### Reports (Phase 6)
- [x] A date range with no data renders an empty state, not an error
      — `test_reporting::test_an_empty_period_is_calm_not_an_error`, `test_reports_routes::test_an_empty_shop_renders_calmly`
- [x] Reports over a large dataset stay responsive
      — `test_reporting::test_reports_stay_fast_on_ten_thousand_sales` (10,000 sales, < 1 s each)

### Local network and offline operation (Phase 7)
- [ ] The server auto-starts correctly after a PC restart
- [ ] A locked or unexpectedly closed database file recovers cleanly on next start
- [ ] The documented backup restore procedure is tested, not assumed
- [ ] The server's LAN address does not silently change under the cashiers' feet

### Windows install and packaging (Phase 7)
- [ ] Fresh install succeeds on a clean Windows VM with no developer tools present
- [ ] Uninstall removes the application but preserves the database by default
- [ ] Upgrade-install preserves existing data
- [ ] Missing WebView2 runtime is detected and handled, not a silent crash

### Hardware-in-loop (Phase 8, manual)
- [ ] Real barcode scanner HID input resolves the correct product
- [ ] Real ESC/POS thermal printer produces a correct 80mm receipt

## 6. Session changelog

*Reverse-chronological. Newest first.*

### 2026-12-17 — Session 42: the developer's end-to-end test found a bug; Sukoon 1.2.2

**Found by the developer** following a step-by-step test of 1.2.1 in the VM (step 33): after
replacing Nestle Milk Pak's online barcode `8961008219561` with `test123` on the worklist, scanning
`8961008219561` still added the Milk Pak. The worklist had switched it off correctly
(`is_active = 0`); the till's `resolve_barcode` found nothing; but the till then falls back to
`list_products`, whose barcode match ignored `is_active`, and it found exactly one product.
**Reproduced before fixing**, on a throwaway database, with Stock's own Deactivate button: the same on
1.2.0's code (a temporary worktree of `v1.2.0`) — any deactivated barcode has rung up its product
this way since 1.0, against ADR-0009. 1.2.1 made it matter: ADR-0048 §4 (a wrong online code
replaced) and §5 (undo) rely on switching barcodes off.

**Fix (`3b9da56`):** `list_products` matches active barcodes only; names and SKUs unchanged (a
deactivated code is no longer found by Stock's search either). Three tests, shown failing without
the fix. Linux 883 passed. Version `73f082a`; tag `v1.2.2`. **1.2.1 was never sent to the client.**

**Release:** Windows — the five affected test files only (130 passed), not the full 37-minute suite:
the only change since 1.2.1's full Windows run is this one-line query and its tests. Installer
`Sukoon-Setup-1.2.2.exe`, 30.3 MB, SHA-256 `faa1169866ad35c63aecf840069155a478e951320fea9ba26b787efde3b9eccd`.
**Upgraded over the VM's 1.2.1** holding the developer's test session (v3 import, 10,766 products,
19 sales): no migration (none was needed), all 22 tables' row counts and every total identical, and
on that data `8961008219561` now finds nothing while `test123` and the name search still find the
Milk Pak. Sheet `Sukoon-Upgrade-to-1.2.2.pdf` (1.2.1's, renumbered).

**A lesson for checks, not the product:** a plain file copy of `sukoon.db` misses changes still in
`sukoon.db-wal` (6 MB on the VM) and showed a stale database; copy with SQLite's backup API, as
Sukoon's own `backup.py` already does.

---

### 2026-12-17 — Session 41 (cont.): Sukoon 1.2.1 released

- **Commits:** `65a74a8` + `6050c70` (the work, PR #2 merged by fast-forward), `d5a003f` (version
  1.2.1), pushed to `main`; tag `v1.2.1` on `d5a003f`.
- **The VM would not start:** its DVD drive still pointed at the Windows ISO, deleted from
  `~/Downloads`. Ejected (`virsh change-media win11 sdb --eject --config`); the VM boots from its own
  disk. The host has 6.9 GB RAM with 4 GB given to the VM — the build and suite are slow.
- **Windows suite:** 873 passed, 2 failed, 5 skipped, **37 min** (1.2.0: 11 min). The two failures
  were `test_startup.py`'s log-file timing tests; rerun alone on the idle VM both pass (10.9 s) —
  the known "busy VM breaks timing tests" case, not a regression. Linux: 880 passed.
- **Upgrade proven over the VM's installed 1.2.0 shop data** — which includes a real 1.2.0 import of
  the client's original list (8,111 import rows, 7,584 products), 17 sales, 6 refunds, 4 Khatas:
  installer exit 0 and "finished with no problems"; Sukoon took
  `pre-upgrade-20261216-194606-abb9f3b8c306-to-3f6eee5a8608.db` itself and migrated to
  `3f6eee5a8608`; **all 22 tables' row counts and every total identical before and after** (sales
  Rs 23,050.45, Khata balances and ledger −Rs 7,950, stock 45.5, the sum of prices), integrity ok, no
  foreign-key problems; Windows lists 1.2.1; the new routes answer (`/stock/import/1/labels`,
  `/till/price`) and the live stylesheet carries the new classes.
- **Installer:** `Sukoon-Setup-1.2.1.exe`, 30.3 MB, SHA-256
  `35a22e179d4758e406de3e9282bc382df339ab3fdaa6fe5d219356871b238df3` (same on the VM and the
  developer's copy).
- **Hand-off:** `Sukoon-Upgrade-to-1.2.1.pdf` (2 pages); `docs/handover/README.md` lists what to send.
  The developer said the client has **only a few products** of his own, so duplicates after the import
  are handled by a line on the sheet (delete the copy without a barcode) rather than by code.
  **Not yet revised:** the owner's manual still describes 1.2.0's "0 in stock can't be sold".

---

### 2026-12-16 — Session 41: Haseeb's PASS, version 3 checked, review fixes, merge

**Haseeb's agent tested `65a74a8`: PASS** (issue #1) — 873 tests; every one of the 10,758 imported
barcodes resolved to the right product at the file's price; owner choice simulated for all 123
groups: 10,881 products, 11,062 barcodes, none lost. He agreed to leave the delivery stock-limit
point (ADR-0049) until the client hits it.

**Version 3 of the pack** (11,597 rows; on the developer's machine only) fixes our findings: no
978/979 or online `2…` codes, the junk names gone, ARY prices over Rs 5,000 no longer divided by
100 (PediaSure 850 g Rs 7,000, Ensure 850 g Rs 6,140). Checked here, not taken on trust: every
check digit valid, no repeats; the 7,950 shop items have the same names and prices as v2; only
47 rows changed, all inside the 49 same-name groups with one price (made identical so Sukoon
merges them), no price changed. Fresh database through the real routes: **10,758 products, 535
parked, 255 rows in 123 groups to choose, 49 merged, 10,807 barcodes attached, 0 not attached,
395 flagged** — Haseeb's numbers exactly. The client test sheets (30 shelf-check items, 24 shop-code
labels) match v3; the label sheet is valid only with v3 (shop codes were renumbered).

**Migration over a populated 1.2.0 database** (local): existing import rows kept, new columns
empty, foreign-key check clean. The Windows-VM installer upgrade is still owed at release.

**Code review of PR #2** (`/code-review medium`) — five real findings, fixed with a test each:
a same-name copy repeating its barcode was wrongly listed "not attached"; a till-priced item could
record another product's barcode on its sale line; long names pushed the price off shop-code
labels (caption now shortens the name, keeps the price); a different code scanned on the worklist
switched the online one off silently (now said); confirming one online code cleared every flag
on the product (now only the scanned code). ADR-0048 §2/§4 updated. One finding **not taken**:
reading `8961000123456.0` as a barcode — the same Excel conversion drops leading zeros, so it
stays "damaged" rather than guessed.

---

### 2026-12-15 — Session 40: barcodes in the import, sell before counting, price at the till

**Why:** Haseeb Ahsan (works with the client) rebuilt the client's product list with a barcode on
every row — 559 real (158 survived Excel, 401 found online), 7,391 new `200…` shop codes, 3,725
extra catalogue products (561 without a price) — and asked, through GitHub issue #1 and an
emailed pack (`SUKOON_CHANGES_SPEC.md`), for Sukoon to import them and sell the same day. His
agent tests our commits against the real file. The pack's CSVs stay on the developer's machine,
outside the repo.

**Decisions (the developer, 2026-12-15), each written before the code:**
- **ADR-0048** — barcodes in the import (amends ADR-0043 §1, §2, §5).
- **ADR-0049** — a never-counted product sells (supersedes ADR-0047 §1; restores ADR-0025 §3–4).
- **ADR-0050** — an Admin prices a parked import row at the till (ADR-0047 §2, one exception).
- Git: session 39's fix committed to `main` (`72f7a87`) first; this work on `feat/barcode-import`
  with a PR "Refs #1", an exception to the trunk-only habit so Haseeb's agent can test a commit.

**Built:** `catalog_import_row` gains `barcode`, `barcode_unverified`, `barcode_note`,
`barcode_product_id` (migration `3f6eee5a8608`, additive). Barcodes are checked at upload and
again at "Add to stock", created in bulk in the same transaction; same-name copies give theirs
to the kept product; a review-screen list **Barcodes not attached**; worklist filter **Check
barcode**; undo deletes or deactivates them. `inventory_service.compute_barcode_variants` makes a
UPC-A code and its 13-digit form one barcode in every lookup and duplicate check. The till: a
never-counted line reads "Not counted yet" and is uncapped, checkout books the shortfall "found at
the till" (the code ADR-0047 removed, restored); a scanned parked barcode opens a price prompt an
Admin approves with name + password (`POST /till/price`). Spec §C: **Print shop-code labels**
by category, 480 labels per PDF (measured: ~20 ms and ~10 KB a label; 7,391 at once would be
~2.5 min and 70 MB).

**Measured on the real pack, fresh migrated database, through the real routes:**
- `TEST_FIRST_20_items.csv`: 20 products, every barcode exact (`017273502551`, `094922849281`
  keep their `0`); `42631637`, `788821150189` and `0788821150189`, `2000000000015`,
  `017273502551` scan to the right product and price; three sold with no stock counted.
- `TEST_CATALOG_5_items.csv`: 3 products, 2 parked; scanning `8961014021585` asks for a price; an
  Admin priced it, it went in the cart, the next scan was an ordinary sale, and it sold.
- Full file (11,675 rows): upload 3.8 s, "Add to stock" 6.1 s. **10,743 products, 581 parked,
  349 rows in 170 same-name groups waiting for the owner's choice, 2 identical copies merged;
  10,745 barcodes attached, none lost; 394 flagged to check.** Ten random scans all right.
  These differ from the pack README's "7,950 + 3,164, 561 parked": 33 shop items have no price
  (20 parked, 13 inside choice groups), and ADR-0043 imports a differing same-name group only
  after the owner chooses.

**Found in the pack, posted to issue #1 for Haseeb to regenerate:** book-ISBN barcodes (978/979)
including `9789695098097` on a shop item; junk catalogue names still present; two absurd prices
(PediaSure 850 g at Rs 70, Ensure 850 g at Rs 61.4).

**Tests:** ADR-0047's three "uncounted can't sell" tests rewritten for ADR-0049 (counted-at-zero
still refused); 29 new integration tests (`test_barcode_import.py`, one runs only with
`SUKOON_BARCODE_PACK` pointing at the real file) and 16 pure ones.

**Open, with triggers:** a delivery (stock-in) ends "never counted", so a delivery onto a shelf
that already held stock can under-cap the till (ADR-0049, Alternatives) — revisit if the shop
reports false "out of stock" after deliveries. `matched` barcodes ring up their product until
checked — the **Check barcode** list is the to-do.

---

### 2026-11-09 — Session 39: the client's import refused his own product list

**Report:** on 1.2.0 the client's upload to Stock → Import failed with *"This doesn't look like
a Sukoon product file: no “Name” or “Selling Price” column"* — though his columns were exactly
right. The file itself was not sent to us; the cause below is reproduced, not observed.

**Cause:** `parse_rows` only split on commas. The prepared CSV is comma-separated, so the client
almost certainly opened it in Excel and saved it again. Reproduced: a **semicolon** CSV (Excel's
choice when the Windows list separator is `;`), a **tab-delimited** text file, and an **.xlsx**
workbook each give exactly that message — the header reads as one column, so *both* required
columns are "missing", and the message just repeated the names he already had. Also found:
Excel's **"Unicode Text" (UTF-16)** crashed the parser with an uncaught `csv.Error` (a server
error page, not a message).

**Fix (`catalog_import_service`):** the separator is chosen from the header row (comma,
semicolon or tab — whichever finds the most Sukoon columns; ties keep comma); UTF-16 is decoded;
an Excel workbook (`.xlsx`/`.xls` signature) is refused by name with how to save it as CSV
(ADR-0043 still rules out reading `.xlsx`); any `csv.Error` becomes a plain refusal; a
missing-column refusal now quotes what the first row actually reads, so the next report says
what the file contained. 9 new tests; **822 pass**, `ruff` clean. **Not yet released** — needs a
1.2.1 build and the upgrade-over-installed-data proof before it goes to the client.

---

### 2026-10-29 — Session 38 (cont. 6): Sukoon 1.2.0 released

- **Commits:** `5d7df5e` (the work) and `ffeca6f` (version 1.2.0), pushed to `main`; tag `v1.2.0`.
  The client's product list is **not** in git: the repository turned out to be public (an
  unauthenticated GitHub API call answers 200), so `Grocery_Items_list.csv` and `docs/import/*.csv` are
  gitignored. `gh`'s active account (`eng-adan`) reports "suspended"; pushing uses SSH as the owner
  (`GondalAbdullah`), which works.
- **Windows suite:** 809 passed, 4 skipped (the real-file import test, by design, and the three skipped
  before), 11 min.
- **Upgrade proven over the VM's installed 1.1.0 shop data** (16 sales, 6 refunds, 4 Khatas): installer
  exit 0 and "finished with no problems"; Sukoon took `pre-upgrade-20261028-224349-1bf82363992f-to-abb9f3b8c306.db`
  itself, migrated to `abb9f3b8c306`, and every count and money total (sales Rs 23,000, Khata balances
  and ledger both −Rs 7,950, stock 36.5) is identical before and after; the import tables exist; the
  live stylesheet carries the new screens' classes; `/stock/import/` exists and asks for sign-in.
- **Installer:** `Sukoon-Setup-1.2.0.exe`, 31.7 MB, SHA-256 `1caf906bbbd0389ce515fcf38dcb5163d6e1d035462dec61bdf9937a0ae061ff`
  (same on the VM and the developer's copy).
- **Hand-off:** `Sukoon-Upgrade-to-1.2.0.pdf` (2 pages: what's new, stock must be entered before items
  sell, Shop details, the test print with rulers, importing); the owner's manual updated for 1.2.0;
  `render-upgrade.js` takes the version as an argument.

### 2026-10-29 — Session 38 (cont. 5): the till — no create-at-till, and 0 in stock can't sell (ADR-0047)

**Found by the developer at /till:** typing "shezan" offered to *create* a product though several Shezan
products exist — the till resolved only a unique match and sent everything else to ADR-0011 §2's
create form. And a product with 0 in stock could be sold: ADR-0025 §3 (client's choice, Sept) left
never-counted products uncapped, which after the import meant the whole catalogue.

**Decided by the developer:** remove the create form; for stock, offered block-unless-Admin-approves
(recommended) / block always / warn only, with the consequence that nothing imported sells until
counted — he chose **block always**.

**Built:** every product capped at its level (`_room_milli` has no never-counted case; `record_sale` no
longer books found-at-till); typed text matching several products shows a **pick list** (≤ 20, with
price and stock, out-of-stock disabled, refused server-side too); no match → "Nothing in the catalogue
matches"; `/till/new` removed (`product.create_provisional` stays seeded, unchecked). The import
worklist gained an **In stock** box (a `correction` movement, `stock.adjust`). Test fixtures that sold
never-stocked products now stock them first; the reporting scenario's totals are unchanged.
**Verified:** 813 tests; real Chrome — "shezan" lists 3 with stock, out-of-stock disabled, choosing the
in-stock one adds it, an out-of-stock item typed in full is refused, an unknown code offers nothing.

### 2026-10-29 — Session 38 (cont. 4): the client's receipt requests; exact amounts (ADR-0046)

**Asked for (the client, via the developer):** date as DD-month-YYYY, no cashier name, the shop's
name and address at the bottom, formatting "like Imtiaz / Al-Fatah", and then no till name and no
Rounding line — the exact total. Clarified with the developer: an item table, item names in
capitals, 28-Oct-2026; and, offered what an exact total means for payment, **exact everywhere**.

**Built:** the receipt rebuilt — Invoice and Date (28-Oct-2026 07:30 PM) only; ITEM/QTY/RATE/AMOUNT
table in capitals (long names on their own line; 58 mm falls back to two lines per item); Items and
Qty; NET AMOUNT bold and double height; paid by, cash, change; thank-you and the shop's name,
address and phone centred at the bottom. **Settings → Shop details** (new `shop_profile` service:
name, address, phone; the never-set `shop.contact` read as a fallback address; statements use it).
Money: `compute_bill_total_paisa` is the subtotal; refunds exact, still capped per sale; Khata
payments may carry paisa (limit stays whole rupees); Khata screens, statements, WhatsApp amounts and
the till's change show paisa. **Verified:** 813 tests; real Chrome — Rs 561.50 due, no Rounding, Exact
= 561.50, change from Rs 600 Rs 38.50 on the till and the completed sale; the PDF receipt rendered.

### 2026-10-28 — Session 38 (cont. 3): receipts for 80 mm paper; cost and low-stock in the Stock list

**Stock list:** two columns, Cost ("unknown" when unset, never Rs 0) and Low at ("—" = no check).
Shown to cashiers too: product detail already showed them cost.

**Receipt printing (O-25), configured for 80 mm without the self-test page:** the developer asked for
it now rather than waiting for the shop's photos. Characters per line became a **setting**
(`receipt.chars_per_line`: 48 — the default, most 80 mm printers; 42; 32 for 58 mm), chosen on the
Settings printer form; both the ESC/POS and the PDF receipt lay out to it (the PDF sizes its font to
fill the 80 mm roll). The shop name prints bold at double width and height when it fits (ESC ! 0x30),
double height only when too long, and is word-wrapped, not cut. The test print shows a ruler at 48,
42 and 32 characters so the shop can see which fits and switch without a release. **Not verified on
the real printer** — the 48 default is a guess the test print confirms or corrects, and whether the
shop prints through ESC/POS or a PDF via the browser is still unknown (O-25's photos).

### 2026-10-28 — Session 38 (cont. 2): round the bill once, not each line (ADR-0045)

**Asked for:** the till should show Rs 150.50 on the line, not Rs 151, and the paisa in the bill's
total. Offered how to settle paisa at payment (round the bill once / round only cash, leaving paisa in
the Khata / no rounding); **he chose rounding the bill once, visibly**.

**Built:** `money.line_total_exact` — lines exact to the paisa (a weighed fraction of a paisa
half-up); `pricing.compute_bill_total_paisa` — the subtotal rounded half-up to the rupee; the till
and receipt show a **Rounding** line when non-zero (never stored: `total − subtotal`, no migration);
the receipt now prints `3 x Rs 150.50` on each line (the missing unit price noted 2026-10-23); the
till's weigh preview and the refund preview show paisa. A refund's total is rounded to the rupee and
capped per sale — one that takes everything left returns exactly what was paid minus earlier refunds
(pending included), so a sale's refunds always sum to its total. Total, cash, change, the Khata,
limits, statements and WhatsApp stay whole rupees.

**Reports:** takings come from sale totals (rounding included); category/product/profit from exact
line totals, so they can differ by ≤ 50 paisa a sale — stated in the ADR.

### 2026-10-28 — Session 38 (cont.): paisa in product prices (ADR-0044, amends ADR-0007)

**Decided by the developer:** ADR-0007's whole-rupee rule was his deliberate choice, but the shop's
data uses paisa (2,955 costs in the export), so Sukoon should keep it rather than round it. Offered
three scopes (cost only — recommended as smallest; cost and price; paisa everywhere); he chose
**cost and selling prices**. Payments, change, Khata and every line total stay whole rupees.

**Built:** `money.parse_rupees` (exact via Decimal, a third decimal refused, a ceiling of 100 crore)
replaces the float parsing in Stock and the till; `money.format_rupees` shows `Rs 105.50` only when
there are paisa (the `rupees` filter, receipts, reports, labels); every price box takes
`step="0.01"`; `inventory_service.validate_price` replaces `validate_whole_rupee`; the importer keeps
the file's paisa (`4.30` stays Rs 4.30). No migration: storage was always paisa.

**Found while tracing it, fixed:** refunding a line in pieces could return more than it was charged
(3 × Rs 105.50 charged Rs 317 would refund Rs 106 × 3 = Rs 318) — already possible with weighed goods,
ordinary with paisa prices. A line's refunds now sum to exactly its charge: the last piece returns
what is left, any other is capped at it, pending refunds included.

**Found in the browser, fixed:** editing a product with a mistyped price (`105.505`) gave a **500
page** — the edit route parsed the price before its error handling (the barcode price-override route
too). The old float parser had the same hole; the number box's `step` hid it. Now a message on the
form, with route tests.

**Verified:** money/parsing/refund/route tests added (parse never via float, display, Rs 317 for
3 × Rs 105.50, refunds summing to exactly the charge incl. pending); real Chrome on a scratch
database — product form saves and re-shows 105.50 / 4.30, a third decimal is a message, the till
shows "Rs 105.50 / unit", 1 item Rs 106, 3 items Rs 317, cash and change whole rupees.

### 2026-10-28 — Session 38: importing the shop's product spreadsheet (ADR-0043)

**Asked for:** turn the client's OpenSourcePOS export into a file Sukoon can import, with the
barcodes removed, and build an import that opens a screen where the owner fixes entries himself —
scanning real barcodes from the items, correcting cost and price, categories.

**Built:**
- `scripts/prepare_product_import.py` → `docs/import/sukoon-products-import.csv`: 8,111 products,
  columns `Name, Category, Cost Price, Selling Price, Low Stock Level`; 5 junk rows dropped
  (`test`, four barcodes in the name column); barcode-sized costs and zero costs blanked.
- Two tables (`catalog_import`, `catalog_import_row`, migration `abb9f3b8c306`). Upload stages rows;
  the review screen: ready / choose which to keep (169 groups, 377 rows in the real file) / need a
  price (20) / skipped (134, mostly identical copies). Add to stock: one transaction.
- The worklist: search, the cursor lands in the first result's barcode box, scan, Enter (htmx), the
  row leaves "No barcode yet", the cursor returns to search. A taken barcode is refused naming its
  product. **A changed selling price still asks for the password** (ADR-0008 §5); nothing else does.
- Undo: deletes unused products, deactivates any already sold or counted.

**Decided along the way (in the ADR):** 2,955 costs carry paisa (OSPOS averages) — rounded half-up
to the rupee per ADR-0007's invariant, the file's figure shown beside it on the worklist. A row
with no selling price can't become a product (it would sell at Rs 0); it waits on the review
screen for a price. Duplicate groups need an explicit tick or "Skip all" — an empty submit is
refused, so nothing is skipped by accident.

**Caught by measuring, fixed:** the first version made products one by one: 24 s to add the real
file, 29 s to undo. Batched the SKU counter and flushes (2.5 s), and found undo was slow because
SQLite checked every deleted product against an unindexed `catalog_import_row.product_id` —
indexed it (0.25 s).

**Verified:** 35 parsing tests + 30 integration tests (incl. the real file end to end, all-or-
nothing, cashier 403 on every route); full suite **750 passed**, ruff clean; migration up, down and
up on a copy of the dev database with `flask db check` clean; and the whole flow driven in real
headless Chrome on a scratch database — upload, decide a group, price a row, add 7,582 products
(3.7 s), search → scan → saved by htmx → row gone → cursor back, duplicate barcode refused, price
change refused without the password and saved with it, the scanned barcode found from Stock.

**Not done:** not released (no version bump, no VM build). The till still only finds an unscanned
imported product by a name unique enough to match one product; "Is this one of these?" on an
unknown scan is noted in the ADR as a later change.

### 2026-10-23 — Session 37: the receipt printer and the product spreadsheet — answers only

**No code changed**, at the developer's request. Two questions from the client:

- **Receipts print badly.** From a photo of a printed receipt and of the printer's box (Black Copper
  BC-85ACG1, 80 mm, USB/serial/LAN): the shop name isn't styled and the 42-column layout leaves space
  on 80 mm paper. Can't be configured from the box alone — the IP, characters per line and current
  settings are unknown. A checklist went to the shop (self-test page, Settings screen, back panel,
  network cable). Recorded under O-25.
- **Seed the inventory from a spreadsheet.** The client's OSPOS export meets ADR-0011 §4's trigger.
  Analysed (barcodes destroyed by Excel, duplicates, missing prices, 261 category spellings, no stock
  counts). The developer decided categories (he maps them from `docs/import/category-mapping.csv`),
  duplicates (owner picks on a review screen) and suspect rows (import as "Needs completing").
  **Recorded as O-28 and held open** until the client confirms; no ADR yet.

### 2026-10-13 — Session 36: several Khatas on one phone number (ADR-0042)

**Asked for:** a customer (the example was "Ali") wants separate Khatas on his own phone number:
one for home groceries, one for his office, one he runs for his brother.

**What was already true, and what wasn't.** ADR-0013 never had a unique constraint on the phone, so
Sukoon could already store this. What got in the way was the design around it. The duplicate
warning asked "Same person?" and told the cashier to use the existing Khata. Three identical
"Ali Raza" rows couldn't be told apart at the till. Each Khata had to be confirmed again. The most
serious problem, found while tracing the change: **none of the approved WhatsApp messages said
which Khata they were about**, so Ali would get three "New balance" messages with different
figures and no way to tell them apart.

**Decided by the developer, five questions:** an optional **label** column (not just typing it into
the name); **each Khata keeps its own limit** (three Khatas can owe three default limits; an Admin
lowers them per Khata if wanted); a number already confirmed on another active Khata **carries
over, recorded** as `same_number` with its source; a Khata on someone else's number is **not
treated differently**; **every money message names the Khata**, one wording for everyone. All
recorded in [ADR-0042](adr/0042-several-khatas-on-one-number.md), which amends ADR-0013, ADR-0030
and ADR-0032 (pointer lines added to each). The wording change costs no Meta re-approval, because
nothing has been submitted yet (O-23 note added).

**Built:**
- Migration `1bf82363992f`: `customer.label` (≤ 40) and `customer.phone_verified_from_customer_id`.
  Existing rows migrate with no label, so every name reads exactly as before. Tested up, down and up.
- `Customer.display_name` ("Ali Raza (Home)"), used everywhere a Khata is named: Khata list and
  detail, the till picker and chip, payment, statement screen and PDF, receipt, Insights, the
  outstanding-credit report and CSV, the WhatsApp log, flash messages and errors.
- `khata_service`: label cleaning, the name+label rule (case and spacing ignored; checked only when
  the name, label or number actually changes, so a pre-existing pair of identical rows can still
  have its notes edited), carry-over on open and on a number edit, label in search. `update_contact`
  now takes `label` as a required keyword, so no caller can wipe a label by omission.
- The form has a Label field. The duplicate panel now reads "This number already has a Khata: …
  Open another Khata on it?" and says when the confirmation will carry over.
- WhatsApp: the four money templates gained a `{khata}` blank. A row queued before this change is
  filled from the customer at send time rather than crashing (none exist in the shop; sending has
  never been on).
- Owner's manual: a "One customer, several khatas" paragraph (page 19), PDF regenerated (still 32
  pages). The developer handbook's quoted wording is updated, and the glossary has *Khata label*
  and *Carried-over confirmation*.

**Tests:** 25 new in `tests/integration/test_several_khatas.py`, covering every consequential case
in the ADR, from opening Ali's three Khatas through two WhatsApp messages to one phone that name
Home and Office. A mutation check (rule and carry-over disabled) made 6 of them fail, as it should.
The 12 existing tests that asserted the old wording were updated to the ADR-0042 text. **683 passed**
(654 before), `ruff` clean.

**Not done:** no browser walkthrough this session, no Windows VM and no new release, at the
developer's request; they will test on Ubuntu first and open the VM afterwards.

**Next action:** the developer tests on Ubuntu. Then, on the Windows VM, build a new installer
(the migration runs on upgrade) before it goes to the shop.

**Correction (2026-10-14).** I told the developer that `python -m sukoon.run` would apply the
migration to their local database. That was wrong. The backed-up automatic migration
(`startup.prepare_database`) runs only in the production configuration, where a data folder is
set. In development, `sukoon.run` and `flask run` both use `instance/sukoon.db` as it stands. The
Khata screen then failed with `no such column: customer.label`. Fixed by taking a SQLite backup
(`instance/backups/sukoon-before-adr-0042-20261014-180907.db`, gitignored) and running
`flask db upgrade`. The installed app is unaffected; it still migrates on upgrade. **After pulling
a change with a migration, run `flask db upgrade` on a development machine.**
The same gap hid **Settings** (and Insights) from the sidebar. The development database was
seeded on 15 Sep, before `settings.manage`, `staff.manage` and `report.view` existed, and only
production refreshes permissions on start. Fixed with `seed_permissions()`, which only adds rows. The
README's `flask db upgrade && flask seed` after pulling covers both. That line itself failed with
"Could not locate a Flask application": the README's quick-start never set `FLASK_APP` (only the
longer setup section did). Added a committed `.flaskenv` (`FLASK_APP=sukoon.app`, no secrets), read
only by the `flask` command, so the packaged app is unaffected. Dropped the README's `export` step.

**Released 1.1.0 (2026-10-14), and the upgrade test caught a bug that would have stranded the
shop.** Committed and pushed in four commits: the feature (`10f8c22`), the version bump to 1.1.0
(`21c13a8`, in `sukoon/__init__.py`, `packaging/sukoon.iss`, `package.json` and the installer name
in the handover docs and owner's manual), and two fixes found while releasing:

1. **`54430ef`: 1.0.0 shipped a stale stylesheet.** The compiled Tailwind file was last rebuilt
   15 Sep. Settings, Staff and the backup recovery sheet came later, so classes only they used
   compiled to nothing. That included `font-mono` and `break-all` on the printed backup key. The
   rebuild only adds rules. A new test compiles the stylesheet and fails if the committed copy is
   stale (skipped where `node_modules` is absent, e.g. the VM).
2. **`ca2fcc1`: the 1.1.0 migration failed on real data.** Upgrading the VM's installed 1.0.0
   (3 customers, 15 sales, 10 ledger entries) failed with `FOREIGN KEY constraint failed` on
   `DROP TABLE customer`. SQLite rebuilds a table to add a foreign-key column, and Sukoon enforces
   foreign keys on every connection, migrations included. **Startup's safety net worked:** backup
   restored, Sukoon refused to start, data unchanged (verified). The watchdog retried three times,
   each refused and restored, which left three extra `pre-upgrade-*` backups on the VM. Fix in
   `migrations/env.py`, per SQLite's documented rebuild procedure: enforcement off for the
   migration, then `PRAGMA foreign_key_check`, failing the upgrade if anything broke. This covers
   every future rebuild, not only this one. **Every earlier check had used a database with no
   customers, or customers nothing pointed at.** That is why only the real upgrade found it, and
   it is the strongest argument for keeping that step in every release. A new migration test
   upgrades a customer with a credit sale, a payment and ledger entries; it failed before the fix.
   The Phase 5 migration (`de48cca91869`) also rebuilt `customer` and would have failed the same
   way on a populated database; it was never run on one.

**Proven on Windows for the release:** full suite 681 passed / 3 skipped / 0 failed (9 min 40 s;
see §4 on an earlier slow run). After the fix: migration and startup tests 14 passed. A copy of the
VM's real database upgraded cleanly. Then the rebuilt installer, run silently over the installed
1.0.0, took its backup, migrated, and served: installer exit 0, "setup finished with no problems",
sign-in page 200, all counts unchanged, balances equal to the ledger. Linux: 685 passed.

Tagged **`v1.1.0`** on `ca2fcc1`, the commit the installer was built from.

**Correction (2026-10-14): the client had already installed 1.0.0.** This file, the 1.1.0
release commit and the `v1.1.0` tag message all say he never installed it. They are wrong. The tag
is left as pushed rather than rewritten, and this note is the record. What changes:

- **1.1.0 reaches the shop as an upgrade over live data**, which is the path the VM proved
  (silent install over a populated 1.0.0: backup, migrate, serve, every row kept). The migration
  fix (`ca2fcc1`) was therefore essential, not precautionary. The faulty first 1.1.0 build never left
  the VM.
- **His printed recovery sheet came from 1.0.0's stale stylesheet.** I had said the key "could run
  off the page". That was wrong: it is printed in space-separated groups of four and wraps normally.
  The real defect is the font. Without `font-mono` it printed in Inter, where capital I and lowercase l
  are indistinguishable (confirmed by rendering one sample key under both stylesheets). Base64 keys
  contain both, and a wrong letter typed back from paper leaves the offsite backups unreadable. The
  key itself is unchanged, so **a reprint from 1.1.0 is the whole fix**.
- **A two-page upgrade sheet for the owner**, `docs/handover/Sukoon-Upgrade-to-1.1.0.pdf` (source
  `upgrade-to-1.1.0.html`, `node docs/handover/render-upgrade.js`): a quiet moment, main PC only, the
  SmartScreen click-through, what to check after (Khata balances, Insights, F5 on the other counters),
  the reprint with the reason, and on failure "your data is safe, don't reinstall, send these two logs".
  The manual had no upgrade instructions; a section for future upgrades is worth adding.
- **Manual corrected:** "Khata → Add customer" is "Khata → **Open a Khata**" (the real button).
  Found while checking the upgrade sheet's wording against the templates. PDF regenerated (32 pages).

### 2026-09-23 — Session 35: the owner's manual, and the owner now installs Sukoon himself

**The go-live meeting and acceptance testing were postponed by the client.** Go-live was
2026-09-19 (O-27); it did not happen on the day. The client asked instead for **one document he
can be sent directly**, so he can install and start using Sukoon **without the developer present**.

This changes an assumption baked into `docs/handover/install-checklist.md`, which was written for
"the person installing" meaning the developer, on site. **The owner is now the installer.** Recorded
here rather than silently absorbed, because two things in the checklist genuinely need a second
person and are now the owner's to arrange:

1. **The router reservation** (ADR-0038 §10-A) needs the router password. The manual tells the owner
   to have the installer do it and explains the symptom if it is not done — after a power cut the
   other tills may point at nothing.
2. **The printer is still O-25.** The owner's first test receipt is now literally the first contact
   between Sukoon and any physical printer, with nobody there to diagnose it. The manual says so
   plainly and leans on the PDF fallback.

**Written:** `docs/handover/Sukoon-Owner-Manual.pdf` — 32 pages, A4, English, for a non-technical
reader, and its source `docs/handover/sukoon-owner-manual.html` (rendered with headless Chrome +
`puppeteer-core`; the HTML is the editable original, the PDF is what the client is sent). It covers
what Sukoon is, the two Windows settings that must be right first, installing (including the
unsigned-installer warning), first run, staff and roles, catalogue, stock, till, receipts, khata,
refunds, insights, backups, the other counters, what is switched off, the daily routine,
troubleshooting and a full glossary.

**It states the uncomfortable things rather than omitting them** (Building Software The Right Way):
no password recovery exists and two Admins are therefore mandatory; printing has never met the
shop's hardware; WhatsApp is off until O-23; profit is estimated at today's cost prices and excludes
lines with no cost price; going live without Phase 8 means the shop is the first real test; and
uninstalling makes every DPAPI-protected secret unreadable, leaving the recovery sheet as the only
route back to the offsite backups.

**Relationship to the existing handover docs:** `owner-guide.md` (one page, for the counter) and
`install-checklist.md` (for whoever installs) both stand — the manual is the single self-contained
document for the client and repeats their content deliberately. No code changed; no ADR affected.

**Next action unchanged in substance:** the install checklist still governs go-live day whenever it
happens. Before WhatsApp: O-23. Before relying on printing: O-25.

### 2026-09-18 — Session 34: the gaps the developer's own testing found, and offsite backup proven

Testing the packaged app as an Admin turned up three things the shop needs that **did not exist**,
plus four bugs only the real window could show. All fixed, with tests. 643 passed, ruff clean.

**Did not exist:**
- **Staff accounts.** Sukoon could create exactly one account - the owner's, on the setup screen -
  so a shop with cashiers had **no way to let them sign in at all**. Now: add staff, reset a
  password (which also clears a lockout), switch someone off, promote a cashier; every change needs
  the Admin's own password; **the last active Admin cannot be switched off or demoted**; accounts
  are deactivated, never deleted.
- **A Settings screen.** The printer could only be configured by editing the database by hand, so an
  installed Sukoon never printed. Settings now also shows the address the other tills use (promised
  by ADR-0038 s10) and backup health.
- **Printing through Windows** (ADR-0039 s1), via the spooler with ctypes, so the shop's USB printer
  keeps its manufacturer's driver. **Never tested against hardware - O-25.**

**Found only by running the packaged window:**
- PDFs opened *in place*: the desktop window has no address bar or Back button, so a receipt trapped
  the cashier until they closed Sukoon. Every PDF is a download now.
- Downloads were silently discarded by pywebview (label sheets did nothing at all).
- The Khata statement's "new window" link opened the system browser, which has no Sukoon session -
  the owner was asked to sign in again to fetch their own statement.
- Any error page was a dead end. All now offer "Go back" and "Back to Sukoon".

**Also fixed:** the weigh box showed **ten times** the weight for a typed amount (rupees over paisa,
x1000 instead of x100) - wrong on screen since Phase 3, though the sale itself was always right
because the server does its own conversion. Guarded by a pure test and a browser check.

**Insights arithmetic verified independently** (the client asked): a hand-worked scenario in
`tests/browser/insights_hand_check.py` - all fourteen figures agree, including a restocked refund
returning its cost and unknown-cost items excluded from profit but counted in sales.

**Offsite backup built and proven** (O-26 closed): encrypted AES-256-GCM on the shop PC, S3 signed
with the standard library, uploaded after each local backup, verified weekly by bringing one back.
The client ran it against their own Cloudflare bucket: uploaded, retrieved, decrypted, 9 sales read.

**Windows packaging, tested:** uninstall keeps the data folder and now leaves nothing behind (the
first run left `sukoon-server.exe`, the same file-handle race as the installer); reinstall after
uninstall works. **Note for the shop: uninstalling removes the Sukoon account, so every
DPAPI-protected secret - the WhatsApp key, the storage secret, the backup key - becomes unreadable
even though the data folder survives. The printed recovery sheet is the only way back to the offsite
backups.**

**Shipped PowerShell scripts now carry a UTF-8 BOM.** Windows PowerShell 5.1 reads a `.ps1` without
one as ANSI: a dash inside a string became a character that ended the string early and broke
parsing. The installer scripts had survived on luck.

**Icons:** the client supplied a JPEG whose transparency had been flattened to a checkerboard; the
artwork is cropped and given real rounded-corner transparency, then used for both programs, the
installer, the uninstall entry and every browser tab (`/favicon.ico` had been 404ing).

**Handover documents:** `docs/handover/install-checklist.md` (for whoever installs) and
`docs/handover/owner-guide.md` (for the shop owner).

### 2026-09-17 — Session 33: go-live day 2 — the Windows program, the installer, and proof on a real Windows

Built and tested on the Windows 11 VM, from source to a silent install, a reboot, an upgrade over real
data and a restore.

**Built.** `packaging/`: `sukoon.spec` (PyInstaller 6.22.3, onedir; `sukoon-server.exe` console build
for the boot task, `Sukoon.exe` pywebview 6.2.1 window), `sukoon.iss` (Inno Setup 6.7.3, unsigned),
`install-sukoon.ps1` (account, batch-logon right, data-folder ACL, boot task with watchdog, firewall,
WebView2 check, start-and-verify), `uninstall-sukoon.ps1` (keeps the data), `restore-backup.ps1`.
`requirements-build.txt`. `docs/handover/install-checklist.md` for go-live day. Installer: 27 MB.

**Proven on Windows, not assumed:**
- **Suite:** 579 passed, 1 skipped (the off-Windows-only test).
- **The packaged server** started from `C:\Windows\System32` (where Task Scheduler starts tasks),
  migrated, backed up, served through Waitress, wrote nothing into System32.
- **Silent install**, then **a reboot with nobody signed in: Sukoon served 21 s after Windows started**,
  as `edgar\SukoonService`, and answered **from another machine over the network** (the laptop got
  403 — the setup screen correctly refusing a non-local request).
- **Setup on the packaged build** over local HTTP with CSRF tokens; **the WhatsApp key encrypted under the
  boot task's stored-password logon** — file in `dpapi` format, plain key absent. This settles
  ADR-0035's central "(verify)" for *protect*; *unprotect after a reboot* stays unproven until O-23.
- **Upgrade over real data:** the account, its password, the task, the WhatsApp key and the session key
  byte-for-byte unchanged; the owner signs in; `sukoon.db` inherits the right ACL.
- **Restore drill** (local, the go-live form of ADR-0037 §7): back up → change → restore in ~11 s →
  change gone, owner signs in, server back as SukoonService, and the pre-restore database kept and
  still holding the change, so a restore can itself be undone.

**Found by the Windows run — each would have failed at the shop:**
1. **`No module named 'logging.config'`** — `migrations/env.py` is read at run time, invisible to
   PyInstaller. The safe start-up refused correctly; **but its reason reached only the console**, which
   a boot task doesn't have. Fixed both: hidden import, and refusals written to `sukoon.log` (test fails
   without it).
2. **The installer reported success after its script failed** — Inno Setup's `[Run]` ignores exit codes,
   and the first script died on Windows' 48-character account-description limit. The script now traps
   and logs every failure; the installer runs it from `[Code]` and checks the result.
3. **`icacls … /grant (OI)(CI) /T` stripped every existing file's permissions** — `install.log` ended
   with an empty ACL, readable by nobody. **On an upgrade it would have locked Sukoon out of `sukoon.db`
   and `secret.key`.** Now: grant on the folder, `/reset` the children to inherit. The crash it caused
   exited 1 — PowerShell's own failure code — which the installer read as "finished with warnings";
   exit codes are now 0 / 10 / 20.
4. **The task never ran** — last result `0x41303` "has not yet run", no process, no log. **Registering a
   task with a stored password through PowerShell does not grant "Log on as a batch job".** Granted
   explicitly with `secedit` on every run. Its first verification was itself wrong: secedit lists a
   local user by *name*, not SID — now translated before comparing.
5. **Every upgrade would have reported "Sukoon did not answer"** — the probe hit `/setup`, which redirects
   once an owner exists, and PowerShell 5.1 turns that redirect into an error. Now probes the stylesheet.

Also designed out before testing: Task Scheduler's **72-hour default time limit** (would stop the shop
every three days), group names that break on non-English Windows (SIDs used), the watchdog restarting the
server mid-upgrade (task paused during file copy), and a problem dialog that would hang a silent install.

**Not done yet:** uninstall test; the clean-machine test on a reverted snapshot with Python removed
(ADR-0038 §2); the owner-facing note; the Phase 7 🛑 closing gate. The window (`Sukoon.exe`) is built but
not yet opened on a desktop.

### 2026-09-17 — Session 32: go-live in two days — day 1: safe start-up, backups, CSRF

The client set **go-live for 2026-09-19, replacing paper** (O-27, recorded with its risks after
offering a supervised trial). Day 1 built what protects the shop's data first.

- **`sukoon/startup.py` + `sukoon/run.py`** — production builds the app on the data folder, then
  **migrates with a pre-upgrade backup, restoring it if the migration fails** (ADR-0038 §11), seeds
  permissions, and serves with **Waitress** (ADR-0035 §7). A port already in use is logged.
- **`sukoon/backup.py`** — SQLite online-backup snapshots every 15 minutes (kept only when the data
  changed), `integrity_check` on each, retention 24h + 14 daily, pre-upgrade copies never pruned,
  status in `backups/status.json` (not the database — writing status there would make every
  snapshot differ). **Local only until O-26.**
- **CSRF on every form and htmx request** (Flask-WTF 1.3.0) — the §4 known issue, before the shop
  network. Tokens inserted into all 42 POST forms by a scanner (a regex had merged a GET form with
  the POST form after it); a template guard test fails on any future form without one; token
  lifetime is the session, not Flask-WTF's default hour, which would have failed a sale on a till
  left open over lunch; a rejected htmx request reloads the page with "nothing was saved" instead
  of silently doing nothing.
- **`sukoon/desktop.py`** — the pywebview window (client re-confirmed pywebview over an Edge
  app-mode shortcut): waits for the server after boot; **not in private mode**, which would have
  forgotten the till's name cookie on every close.
- **`migrations/env.py`** — `disable_existing_loggers=False`: with migrations now run in-process, the
  default switched off Sukoon's own loggers after the first upgrade.

**Found by checking, not assuming:** a plain file copy of a WAL database lost not only recent sales
but the `sale` table itself; every new safety test mutation-checked (13 of 14 caught first time, the
14th only after removing both of two redundant safeguards); **a real sale rung in a browser against
the production server with CSRF on** — setup → product → stock in → till → + → cash →
`INV-2026-0001`, zero token rejections — because the whole suite runs with CSRF off and cannot see
a broken htmx path.

**The developer's laptop was force-shut-down** mid-session, most likely memory (7 GB host, 4 GB VM,
suite and Chrome together). Checked afterwards: `git fsck` clean, no empty or NUL-filled changed
files, all Python compiles, all templates parse, the VM's NTFS volume not dirty. Heavy work is now
serialised.

**Linux 580 passed.** Windows run and packaging (PyInstaller spec, installer, boot task) are day 2.
Noted, not fixed: the product form's unit field keeps its default text when typed into ("unitbottle").

### 2026-09-17 — Session 31: Phase 7 part 1 — data folder, generated key, first-run setup

Built the parts of Phase 7 that no client answer blocks, in ADR-0038's order.

- **`sukoon/datadir.py`** — ADR-0036's `C:\ProgramData\Sukoon\` (overridable with
  `SUKOON_DATA_DIR`), created and write-probed at start-up with a message naming the folder;
  and the **generated `SECRET_KEY`** (ADR-0038 §7), created with `O_EXCL` so two starting
  processes can't write different keys — and, since the loser of that race can find the file
  created but not yet written, it waits for the key instead of calling it empty. Called by the
  launcher, never by `create_app`, so tests can't touch a real data folder.
- **First-run setup** (`services/setup_service.py`, `routes/setup.py`, `templates/setup/`):
  shop name, owner's name and password → the first Admin, signed straight in. Every page leads
  there while there are no users. Decisions made while building it are recorded in ADR-0038
  §13–17.
- **Security found and fixed along the way:** no password rule existed; the session cookie's
  cross-site behaviour was left to the browser; `?next=` was an open redirect; and **no form has
  a CSRF token** — mitigated, not fixed, and recorded in §4 with a trigger.
- **`config._sqlite_uri` made pure** — it created directories at import time in the current
  directory, which would have crashed an installed copy started from `System32`.

**Verification, including what the tests missed:**
- **Mutation-checked every security test** by breaking each protection on purpose: 7 of 8 went
  red. The eighth — the concurrency test — stayed green because the mutation removed a redundant
  layer, not the load-bearing claim; removing the claim itself was caught 5 runs out of 5, and
  the code comment now says which part carries the weight.
- **A real browser found what 49 passing tests didn't:** the first owner was an Admin with no
  Khata, Insights or Messages, because a fresh database has no permission rows. Fixed by seeding
  in setup, with a test that fails without the fix.
- **That fix introduced a race** — two simultaneous setups both seeded permissions with the old
  read-then-insert and one crashed on `UNIQUE constraint failed: permission.code`. The existing
  concurrency test caught it. `seed_permissions` now inserts each row atomically (Phase 5's
  settings fix, same pattern); a new four-thread test fails against the old code 5 out of 5.
- Real HTTP against a throwaway server: `/` → setup on this PC, **403 from the laptop's LAN
  address**; screenshots at desktop and phone width, the mistake message keeps names but never the
  password, and a placeholder that looked pre-filled was reworded.
- **Linux 546 passed; Windows 545 passed, 1 skipped** (the skip only applies off Windows), ruff
  clean.

**Honest limits:** the developer's laptop restarted mid-session and ran short of memory with the VM,
the suite and Chrome together — the VM's SSH hung under swap until work was serialised. Not yet
built: the Waitress launcher, migrate-with-backup on start-up, start-up permission seeding, the
worker's key check (part 2); the installer and boot task (need the VM work); printing (O-25) and
the backup upload (O-26).

### 2026-09-17 — Session 30: the Phase 7 grill — 11 questions, 5 ADRs, and a fact that killed the best option

**The two Windows test failures fixed first** (commit `d364359`), and with them a correction:
session 29's claim that both Windows-only paths "work" was too broad. The `msvcrt` lock does.
**DPAPI is conditional** — measured with `CryptProtectData` directly, user-scope encryption
fails `0x5` from a credential-less logon and succeeds the moment the account is signed in at the
console. Session 29 passed only because the developer happened to be signed in at the time.
Linux 497 passed; Windows 496 passed, 1 skipped.

**The grill ran on `docs/proposals/phase-7-packaging.md`** — 11 questions, one at a time, and
**five ADRs Accepted (0035–0039)**, covering all three 🛑 gate items.

- **0035 — how Sukoon starts.** Boot-time background task under a dedicated account with a
  **stored password**, chosen over start-on-login (tills dead after a 3 a.m. reboot) and over a
  passwordless task (**which the measurement above says cannot read the WhatsApp key**). How it
  starts turned out to decide whether WhatsApp survives a reboot — the failure being the quiet
  kind, where only messages stop.
- **0036 — where the data lives.** `C:\ProgramData\Sukoon\`, fixed, uninstall keeps it.
- **0037 — backups (resolves O-24).** The client asked whether a **cloud database based on
  SQLite** exists. It does — Turso/libSQL, and **Litestream** for replication — and Litestream
  was chosen in the session as the better design. **Then it was checked**: its own current
  release says Windows is *not* an officially supported platform, so it was withdrawn rather
  than adopted on an unsupported build. Settled on an **encrypted snapshot every 15 minutes**,
  a **printed recovery sheet** held off-premises, a **weekly self-check** that proves a backup
  can actually be decrypted and opened, and a full restore drill before handover. Measured to
  ground the cadence: **a shop-year is 13.1 MB on disk, 3.1 MB gzipped** (43,800 sales,
  175,200 line items) ⇒ ~170 MB/day, ~5 GB/month at year-end.
- **0038 — packaging and delivery.** One-time setup screen creates the first Admin (an installed
  copy previously had *no way* to make an account); generated `SECRET_KEY`; no sample data ever;
  two supported network setups (router-reserved, or a fixed Windows address where there is no
  usable router — raised by the developer in the session, since "every shop has a router" was an
  assumption); no auto-update; unsigned installer. The clean-machine test is
  snapshot-and-revert — **the weaker option, chosen for disk space, with its weakness and two
  mitigations written into the ADR rather than glossed**.
- **0039 — printing.** The client's "USB thermal printer" collided with 0035: a printer
  installed under the owner's login **may be invisible to the background account**, so receipts
  would print while the owner is signed in and silently fall back to PDF when they aren't. Print
  through the Windows spooler, install the printer machine-wide, and verify — **O-25**.

**Opened:** O-25 (printer model, and the machine-installed printer question), O-26 (storage
provider, region, cost and whose account). **Recorded as client-reported rather than verified:**
fixed broadband, wired Ethernet with router access, USB printer.

**No Phase 7 code written** — the grill's own rule. Next session starts on ADR-0038 §6.

### 2026-09-16 — Session 29: a Windows VM, the Windows-only code finally run, and the client's offsite-backup request

**Handbook.** Published "The Sukoon Handbook" for the developer (business + technical, every
feature with its reasoning) — the companion to session 21's field manual. Committed at `docs/sukoon-handbook.html` (session 30 — it went in with the grill
commit; kept deliberately, since a handover document belongs in the repository).

**The client asked for the database to be mirrored to Neon** as protection against losing the
shop PC. The need is accepted — D7 as first written keeps every backup on the same machine.
The *destination and mechanism* are not decided: written up as **D7a/D7b** in the Phase 7
proposal and **O-24**, recommending an encrypted SQLite backup to object storage over a row
mirror (a mirror duplicates the schema forever, needs an unspecified sync engine, and makes
the restore path a converter exercised once in a disaster). Neon as the *live* database is
refused against ADR-0001's offline-first requirement. **No code** (commit `f0dc3fb`).

**Windows VM (answers U1's "who builds and where").** libvirt/KVM guest `win11`
(Windows 11 build 26200, 4 GB RAM, 39 GB free) on the developer's laptop, reachable at
192.168.122.35 over key-only SSH from the host; PowerShell set as the SSH shell; Python 3.12.10
and Git 2.55 installed with winget. The repo was moved in as a **git bundle**, so no GitHub
credential exists in the VM. First run of the suite on Windows: **494 passed, 2 failed,
1 skipped in 127 s**.

**What that proved:** the two `pragma: no cover` Windows paths carried since Phase 5 — DPAPI
key encryption and the `msvcrt` worker lock — **work**. A separate probe held the lock in a
child process, confirmed a second process is refused, killed the holder, and re-acquired
0.1 s later. **What it found:** two *test-side* Windows bugs (an immediate re-acquire that
races Windows' asynchronous lock release, and a fixture read without an explicit encoding),
both recorded in §4 and unfixed as of this entry.

**Note for Phase 7's install testing:** this VM now has developer tools on it, so it no longer
satisfies the specification's "clean Windows VM with no developer tools" requirement for the
fresh-install test. A snapshot of this state exists; the clean-machine test needs either a
second VM from the same ISO or a rebuilt one (D1's manual checklist).

### 2026-09-15 — Session 28: Phase 7 grill prepared, not started

Wrote [`docs/proposals/phase-7-packaging.md`](proposals/phase-7-packaging.md) for the
mandatory Phase 7 grill: the spec's requirements and 🛑 gate items, what ADR-0001/0023/0024/0033
already fix, **six problems no document had raised** (U1–U6: no Windows build/test environment
here; login auto-start leaves tills dead after an unattended reboot and decides DPAPI's account;
closing the window must not stop the shop; the Flask dev server can't ship; no first-run account
creation or generated `SECRET_KEY`; raw USB printing on Windows), and twelve decisions with
recommendations. Unconfirmed Windows facts marked **(verify)**. **No code written, nothing
decided.**

### 2026-09-15 — Session 27: Phase 6 — Reports & Dashboard

Read Phase 6 and Figure 6. Two things had no decision; asked: **who sees reports** (client:
Admin only) and **how profit is computed**, given `sale_item` doesn't snapshot cost (client:
today's cost prices, clearly labelled — recording cost at sale would change ADR-0016 and need
a grill). Wrote [ADR-0034](adr/0034-phase-6-reporting-policy.md) before code, resolving O-10
from the spec's own step 3. **Corrected the ADR before building:** its first draft said no
sales are loaded into Python, but SQLite can't convert timezones, so shop-time buckets must read
timestamp and amount — §11 now says so.

**Built:** `reporting_service.py` (periods and comparisons in shop time; SQL aggregates with
the per-line cost rounding done in integer SQL; five reports as one `ReportDoc` rendered to the
screen, CSV and an A4 PDF), `routes/reports.py` (Insights, reports, exports; `report.view`),
Insights and report templates, Insights in the rail and on the landing page, a read-only
`Sale.customer` relationship (no migration), `clock.format_clock` / the `shop_clock` filter.
Phase 2's stock-value tile moved to the money rounding rule so it matches the report (§12).

**Chart:** loaded the dataviz guidance first; ran its palette validator on the two bar
colours — its categorical checks don't apply to a one-hue emphasis chart (it says so), but its
contrast warning does (1.2:1 for the context bars), so the chart has labels, a labelled peak, a
hover/focus readout, and a by-hour table in the Sales report as relief.

**Found by tests or screenshots and fixed:** the per-sale timezone lookup (3.6 s → 0.19 s on
10,000 sales; the budget then tightened from 3 s to 1 s); leading-zero times; left-aligned
margins; internal "ADR-…" references in owner-facing report notes; PDF headings misaligned and
truncated. **My own slips, stated:** two wrong hand-calculated expectations (above); a
seeding script that tried to sell past the Rs 10,000 credit limit — which the app correctly
refused; assertions expecting an escaped apostrophe in literal template text (again).

**Verification:** 497 tests, ruff clean, coverage 95%. DoD in §4m.

### 2026-09-15 — Session 26 (cont.): Phase 5 gate closed

🛑 Put to the client: close Phase 5 now with the real send deferred, hold it open until a
real send, or test it themselves first. **Chosen: close now; first real send tracked under
O-23**, which now carries a hard rule that sending isn't switched on in the shop before it.
Next: Phase 6.

### 2026-09-15 — Session 26: Phase 5 built

Built against ADR-0027…0033 in three committed parts.

**Part 1 — queue, consent, rules.** Migration (consent columns; `message_daily_count`;
`statement_run`; nullable `notification_queue.customer_id` for test sends), tested up/down
with an existing customer who stays not opted in. `policy.py` and `templates.py` pure (the
approved wording asserted character for character). `queue.py`: enqueue (off = nothing,
dedupe), post-commit hooks for credit sales, payments and consent; the worker with an
eligibility re-check, atomic claim and cap reservation, retry/age/permanent handling,
account-level pause with 30-minute checks, and stuck sends abandoned as outcome unknown;
statements with the 1st–8th window; the weekly overdue check; retry, send again, test send.
`APScheduler==3.11.3` pinned (3.11.0 was installed first from a guess, then corrected to the
current release).

**Part 2 — Meta adapter, key store, scheduler.** Standard-library Meta Cloud API adapter
(template sends, PDF upload, a send-nothing check) tested over real HTTP against a local
Graph API stub; **its Meta error-code table is from memory and unverified (O-23)**. DPAPI
key store via ctypes with an owner-only file stand-in off Windows. Scheduler started only
by `python -m sukoon.run`, with an OS file lock released by the OS on a crash (tested by
killing a child that held it).

**Part 3 — screens.** The Admin Messages screen, the consent tick on the Khata forms (a
changed number switches it off even if the box stayed ticked), the one-line WhatsApp
status on every Khata, Admin-only Send reminder within the limits, the paused banner and
rail badge for Admins. Permissions `khata.send_reminder`, `whatsapp.manage`.

**Real bugs found by tests, fixed:**
- **Reserving the daily cap before claiming a message** let two racing workers both reserve
  for one row, briefly inflating the count so a third was told "limit reached" early.
  Now claim, then reserve.
- **A pause triggered an immediate account check** on the worker's next minute instead of 30
  minutes later (ADR-0029 §9) — pausing now records the failure as the latest check.
- **`settings_service.set` read-then-insert raced:** two workers pausing at once both
  inserted the same key and crashed. Surfaced as a *flaky* full-suite failure, not
  reproduced by the standalone race test — investigated rather than rerun. Now one atomic
  upsert that refreshes only that row's cached copy. **A thread-barrier regression test
  was written first and passed even without the fix**, so it was replaced with a
  deterministic test that fails on the old code with the same IntegrityError.

**Test-side mistakes, stated:** the thread-safe fake's lock was never created (a
dataclass subclass's `__post_init__` didn't run) — every send raised, which the queue
correctly treated as retryable; a lock-holding child process didn't keep a reference to
its lock, so GC released it (the app's scheduler keeps its reference — checked); an
over-claiming comment said a base64 key file wasn't readable plain text (reworded: base64
is not protection).

**Honest limits:** the Windows DPAPI and `msvcrt` paths are untested here (Phase 7); the
Meta error mapping and API version are unverified (O-23); no real send yet. Also caught on
the Messages screenshot: the key card claimed "stored encrypted" on Linux — now says "not
encrypted" off Windows, with a test.

**Also:** the test config's key and lock paths moved to a temp folder, so a test saving a
key can never write into the project's `instance/`. README status (said Phase 2) updated,
with how to run with background jobs.

### 2026-09-14 — Session 25: the Phase 5 grill

The developer started `/grill-with-docs docs/proposals/phase-5-notifications.md` (the
developer answered for the client). 26 questions, one at a time; **7 ADRs, 0027–0033**,
all Accepted; 15 glossary terms.

**What got sharper than the proposal:**
- **Account ownership and billing decided the provider**, not technical merit: the
  owner's Meta account, a new SIM, the owner's card (ADR-0027).
- **Consent became a migration** (ADR-0028), and it **contradicted ADR-0013 §4**'s neutral
  notice — named and resolved: the tick comes first, confirmation decides what is sent.
  Eligibility is re-checked just before sending, not only when queued.
- **Customers will reply and nobody can read replies** — found by combining two earlier
  answers; every message now names the shop's reply-to number (ADR-0030).
- **Lock screens and staff-typed names** → credit-sale notices carry an item count, not
  names — a **recorded deviation** from the specification's "items".
- **A whole-account failure** (expired key, declined card) would have become hundreds of
  identical per-message failures → the queue pauses with one Admin banner (ADR-0029).
- **Stale balances**: age limits per message type and "as of" in every money message.
- **A payment receipt** added deliberately — the spec never asked what a customer holds
  after paying (ADR-0032).
- **A bill with no ceiling** → a daily cap of 200 that pauses (ADR-0033).
- **A crash mid-send** → never resent automatically; shown as outcome unknown.
- **The access key**: the first answer (a developer-edited config file) **contradicted
  ADR-0027**'s "nothing to transfer at handover"; the grill named it and the client switched
  to a DPAPI-encrypted key set in-app (ADR-0033 records the reversal).
- **O-20 resolved** (ADR-0031); **O-18's trigger sharpened**; **O-23 opened**.
- Found: ADR-0016's promised "rejects a fourth notification_type" test was never written.

**Believed, not proven** — every Meta platform fact the decisions lean on is in O-23 with
an owner and a trigger; none is encoded as settled. **Deferred with triggers:** delivery
reports and reply reading (ADR-0029 §1), OTP (O-18), the key's exact Windows account
(Phase 7 grill), SIM inactivity (O-23). **No code written.**

### 2026-09-14 — Session 24: Phase 5 grill prepared, not started

Asked to continue. The next step is Phase 5's mandatory `grill-with-docs` session, and
the skill (`~/.claude/skills/grill-with-docs/`, a reconstruction — see B-1) is
human-invoked, so the agent can't run it — and CLAUDE.md forbids skipping it. Its
step 1 is "read the artefact being grilled"; for Phase 5 there was none. Wrote
[`docs/proposals/phase-5-notifications.md`](proposals/phase-5-notifications.md):
the spec's Phase 5 requirements, the constraints already fixed by ADR-0001/0003/0013/
0015/0016/0024/0026, and ten decisions each with options and a recommendation (spec
operating rule 10). Facts not confirmed against a current source (Meta requirements,
limits, pricing) are marked **(verify)** rather than stated as settled. Raised two
things no document had: webhooks need a public address a LAN shop PC doesn't have
(so "sent" can only mean "accepted" in v1), and WhatsApp consent has no column today —
a migration, so it's flagged for the hardest questions. **No code written, nothing
decided.**

### 2026-09-14 — Session 23: Phase 4 — Khata

Read the Phase 4 spec, ADR-0013/0014/0015, the existing credit code (credit sales and
credit refunds already wrote ledger rows) and Figure 4. Four things had no decision —
the permission catalogue had deliberately left "recording a Khata payment" and
"exporting data" uncoded, and nothing said what limit a new Khata starts at, which
matters because a NULL limit means unlimited. Asked the client; answers and the
smaller proposed defaults are in [ADR-0026](adr/0026-phase-4-khata-policy.md), written
before code.

**Built (services first, each with tests alongside):**
- `services/phone.py` — normalisation to E.164, boundary-tested (24 cases). The tests
  caught a real bug before anything used it: "0000000000" was accepted as a foreign
  number (the `00` prefix was stripped, then 8 zeros passed the length check).
- `services/ledger.py` — pure: balance wording (never a bare negative), the over-limit
  check (after the sale), ADR-0015's overdue rule exactly, and statements recomputed
  from amounts with any stored `balance_after` that disagrees surfaced, not trusted.
- `services/khata_service.py` — `post_entry` is now the **only** writer of ledger rows
  and the balance cache; `record_sale` and `approve_refund` were changed to use it.
  Customers, duplicate prompt, confirmation, contact edits (a changed number is
  unconfirmed again), limits/terms, archive-not-delete, payments (whole rupees, one
  transaction, overpayment confirmable), the list with filter counts and overdue.
  The "near limit" 80% was first written with a float (`* 0.8`) and changed to integer
  maths before commit — money rule.
- `record_sale` enforces the limit and records an Admin override on the ledger entry.
- `services/clock.shop_month_bounds` and `services/statements.py` — a statement
  document, its plain-text form (what the fixture compares), and an A4 PDF that lays out
  the same document and paginates.
- Routes and screens: the Khata list/detail (Figure 4), open/edit with the duplicate
  prompt and in-person confirmation, the Admin credit section and archive, record
  payment with the overpayment question, the statement view with month pills and PDF.
  Khata in the rail and on the landing page for anyone with `khata.view`.
- The till: the raw "Customer ID" field is gone. A Khata search (htmx, by name or any
  spelling of the number) swaps the chosen customer into the chip; Complete stays
  disabled on Khata until someone is chosen; over the limit, an approval box takes an
  Admin's name and password, verified through `auth_service.authenticate` so failures
  count toward lockout. The customer clears after checkout and with the cart.
- Permissions: five new codes seeded (ADR-0026 §5). **Existing databases need
  `flask seed` re-run** to receive them.

**Found on the screenshot and fixed:** table headings ignored `text-right` (a
component rule outranked the utility) — which was also the Stock "Price" misalignment
from the developer's walkthrough; fixed once with a zero-specificity `:where()` rule
and a stylesheet test. Initials for "Farooq & Sons" read "F&".

**Test-side mistakes, stated:** two assertions expected HTML-escaped apostrophes where
the text was literal template copy (and one the reverse); a copied attribute name was
wrong (`failed_login_count`). The app was right each time; the tests were corrected.
The first browser runs reused a database a crashed run had already changed — every
"failure" matched the changed data — so the scenario is now rebuilt clean before each
run.

**Verification:** 363 tests, ruff clean, coverage 95%; 12 real-browser checks; the PDF
rendered and checked by hand. Phase 4 DoD in §4k.

### 2026-09-14 — Session 22: shop timezone and stock limits at the till

The client answered session 21's two questions. **O-21:** asked for a
recommendation, then chose it — one fixed shop timezone. **O-22:** "warn earlier —
the moment an item goes out of stock, the + button should stop working."

**A latent bug found before building O-22.** Checking how a stock cap would treat an
item created mid-sale: such a product starts at 0, and checkout refused it —
"Only 0 unit in stock." Proven by a throwaway test, then deleted. **Scan-as-you-go
(ADR-0011 §2) has never worked end to end**; no test had ever sold a till-created
item. Also found that `is_provisional` means "any Tier C field empty" (ADR-0012), not
"created at the till" — it covers most bulk-entered products — so it could not be
the exemption. Put the real question to the client with options; they chose
"no cap for never-counted items, book them as found at checkout".

**Built:**
- [ADR-0024](adr/0024-shop-timezone.md) — `services/clock.py` (`convert` pure,
  `to_shop_time`, `format_shop_time`), a `shop_time` Jinja filter; stock history,
  pending refunds and **both receipt renderers** now read Pakistan time; the invoice
  year is the shop-time year (a sale at 20:00 UTC on 31 Dec is `INV-<next year>-0001`).
  `tzdata==2026.4` added to requirements — Windows has no IANA database, so the
  packaged build would otherwise fail to find Asia/Karachi (it works on the Linux dev
  box, which is how it would have shipped broken).
- [ADR-0025](adr/0025-stock-limits-at-the-till.md) — `inventory_service.counted_product_ids`
  (a stock_in/correction a person recorded; "found" bookings excluded), a
  found-at-the-till shortfall booking inside `record_sale`'s transaction, route
  checks on add / + / set-weight / set-amount with messages that name the product and
  what's left, a disabled + with an amber "That's all of it — N in stock" caption,
  the weigh box shows what's left and carries `max`. `InsufficientStockError` now
  names the product (checkout's race case). `test_checkout_is_blocked_when_stock_is_short`
  rewritten: the cart can't over-ask any more, so it now tests the race (stock taken
  after the item is in the cart).
- **B9 — htmx swaps silently dropped every till error message.** Same class as B2
  (session 19's htmx pass): the toast list sat outside `#till-body` and was only
  rendered when messages existed, so a message flashed during a swap was consumed
  server-side and never shown — "Enter a weight.", "Nothing matched", and the new
  refusals alike. Caught by the browser check, not by pytest. `#flashes` is now always
  rendered and every till swap carries `hx-select-oob="#topbar-sub,#flashes"`.

**Verification.** 267 tests pass (16 new), ruff clean, coverage 95%, `clock.py` and
`sales_service.py` 100%. Real Chrome on a throwaway DB: + disables at the second of
two bottles (opacity 0.35, not-allowed, caption shown, zero navigations); clicking it
does nothing; scanning again is refused by name *and the toast is visible*; − brings
+ back; "Enter a weight." now appears after a swap; a till-created item goes to 3
uncapped and the sale completes; its stock history reads 19:27 (Pakistan) at 14:27
UTC, with the found booking then the sale, ending at 0.

**Follow-up recorded (§4):** the Stock screen still shows never-counted products as
coral out-of-stock.

### 2026-09-14 — Session 21: bug sweep from the developer's walkthrough

The developer (new to retail) sent 15 screenshots of their own walkthrough and
couldn't tell bugs from features. Wrote a plain-language field manual
(`docs/field-manual.html`, untracked; also published as a private artifact) — the
domain vocabulary, each screen in a cashier's-day order, a verified bug/by-design
docket, and a 13-step self-test script. Every docket item was traced to a line,
not inferred from a screenshot. Then fixed them.

**Fixed (each with a test or a real-browser check — see below):**
- **B1 — a disabled "Complete sale" turned teal on hover and looked clickable.**
  `.btn-primary:hover` compiled after `.btn-primary:disabled` at equal specificity.
  Hover is now `:not(:disabled):hover` (still matches `<a class="btn-primary">`).
  Guard: `tests/pure/test_stylesheet.py` fails on any unguarded button hover.
- **B2 — top bar "N items in the cart" lagged one step behind the cart.** Caused by
  session 19's htmx pass: swaps replace only `#till-body`; the subtitle lives in the
  top bar outside it. Every till swap now also carries `hx-select-oob="#topbar-sub"`.
  Guard: `test_every_cart_swap_also_refreshes_the_top_bar_count`.
- **B3 — refund screens said "1.4 unit" for kg goods; pending list said "Sale item
  #12" and "user #2", plus an "(ADR-0008 §5)" in user-facing copy.** Added view-only
  ORM relationships (`SaleItem.product`, `RefundItem.sale_item`,
  `Refund.initiated_by`) — **no schema change, no migration**; name/price snapshots
  untouched. Unit label is read live from the product: acceptable because a unit
  label changing under existing sales would be a data error anyway.
- **B4 — cash shortcuts could repeat an amount** (Rs 3,500 · Rs 3,500; Rs 0 · Rs 0
  on an empty cart) and the teal highlight was static. See §4b.
- **B5 — "Needs attention" double-counted out-of-stock items.** Now low-only; see §4b.
  `test_catalog_summary_counts` extended.
- **B6 — the live "Change to return" showed paisa as rupees: Rs 24,500 for Rs 245.**
  Found only because the browser check tendered more than the total. Introduced in
  session 14's Till conversion (`f363594`) and missed by that session's verification,
  which never exercised a non-zero change. The recorded sale was always right
  (Sale Complete reads the server's `change_paisa`); only the preview was wrong. Now
  `Math.floor(change / 100)`, matching the `|rupees` filter.
- **B7 — `px-4.5` is not a Tailwind class; three panels had no side padding** (the
  till's cash-received panel and two product-detail panels — the flush-left text in
  the developer's screenshots). Now `px-[18px]`. Guard:
  `test_templates_use_no_spacing_class_tailwind_cannot_generate`.
- **B8 — the Refunds icon (rail and landing tile) was a malformed SVG path** rendering
  as a stray hook. Restored Lucide's `undo` second path.
- **D6 — the pending-refunds queue had no way in.** Admins (anyone with
  `sale.refund`) now get a count badge on the Refunds rail icon and a "N refunds
  waiting for your approval → Review" card on the Refunds screen; cashiers see
  neither. New `refund_service.count_pending()` + a context processor (one COUNT per
  page render for approvers only). Tests: `test_only_an_approver_is_pointed_at_the_pending_queue`,
  `test_count_pending_counts_only_what_awaits_a_decision`.

**Verification.** 251 tests pass, ruff clean, coverage 95%. B1/B2/B4/B6 are browser
behaviour, so they were also driven in real Chrome (puppeteer-core) against a
throwaway database — never the developer's `instance/` DB: disabled button keeps its
colour under hover while an enabled one still darkens; removing a row and weighing
an item by htmx updates the top bar with zero navigations; shortcuts read
Exact · Rs 300 · Rs 500 for Rs 255 and hide at Rs 0; tendering Rs 500 previews Rs 245
change and Sale Complete agrees. Admin screens (badge, banner, pending list, stock
tiles, refund units) screenshotted and read.

**Not fixed, raised instead:** O-21 (UTC timestamps, receipts included) and O-22
(out-of-stock items at the till) — both need a decision, not a guess.

**Not a bug (confirmed while checking):** an unweighed loose row has no × until its
weight box is cancelled — two clicks, by design of the inline weigh control.

### 2026-09-12 — Session 20: the Design System §13 DoD, done against real output

Full write-up in §4j. Summary: went through all 9 checklist bullets and all 9
reference screenshots against fresh screenshots of the real running app (and,
for the receipt, an actually-rendered PDF, not the code read cold) — the
review this project's own rules require before a UI phase can close, done as
a real check rather than a formality.

**Found and fixed (not just logged):**
- Till's "Add" button and Refunds' "Find" button were an ad-hoc small pill
  (~22px, no hover state) instead of the shared `.btn-ghost` — switched both;
  now ≥44px with the standard hover treatment.
- The receipt's new footer contact line ran off the edge of the 80mm page for
  a long `shop.contact` string — thermal printers cut long lines off rather
  than wrapping them. Added real word-wrapping (`stringWidth`-measured, not a
  guessed character count) to both the header and footer contact lines.
  Caught by actually rendering a PDF and looking at it, not by reading the
  code. Regression-tested: `test_long_text_wraps_within_the_printable_width`
  asserts every wrapped line's measured width fits, `test_a_long_shop_contact_
  does_not_run_off_the_receipt` renders one end-to-end.
- Login was missing two details the reference has: the date line above the
  greeting, and a role label under each avatar's name. Added both (Alpine
  `x-text` for the date — no route change; the role was already on the `staff`
  query from session 13). Also dropped "· working offline-first" from my own
  placeholder status line — accurate but itself a stray bit of implementation
  jargon on a cashier-facing screen (DoD bullet 1).
- Receipt gained a drawn logomark (teal rounded square + amber dot — no image
  asset exists, so drawn directly in ReportLab) and a footer line repeating
  the shop's contact, closing two real gaps against Figure 9.

**Checked and confirmed clean, not assumed:** zero raw red/orange/yellow
anywhere (grepped `input.css` + `tailwind.config.js` + every template); zero
external network requests (grepped every template, the compiled CSS, and both
vendored JS files for `http`/`https` — the two hits are an inert license
comment and an error-message string, never fetched); zero exclamation marks
or blame-toned copy in any template or `flash()` call; every status pairs
colour with a text label.

**Deviations from a reference screenshot, considered and kept as-is (recorded
here, not silently decided):**
- Sale Complete says "Sale complete" where the mock says "All done" — kept,
  matches the Design System's own body text and the existing test suite.
- Sale Complete omits the "Received" figure the mock shows — kept, matches
  the Design System's own *written* spec for the screen ("the checkmark,
  headline, and change-due figure are the only things on screen").
- Stock list shows "Low"/"Restock" once (in the stock-level column) where the
  mock repeats it as a name badge too — kept single; showing it twice is
  redundant, not more informative.
- The Add Stock modal's quantity control is a typed field, not the mock's
  ±1 stepper — same reasoning as the Till's loose-goods row (ADR-0004/0005): a
  stock correction can be fractional, and a whole-unit stepper can't express
  that.

**One open question, not decided either way:** the cart/stock stepper's ±
keys are 26–42px — exact to the prototype's own stepper (ADR-0006's literal
style authority) but under the Design System's written 44px touch-target
floor. The two governing documents disagree with each other; put to the
client in §4j rather than picked unilaterally.

`ruff` clean; **245 tests pass** (3 new: the word-wrap regression tests).

### 2026-09-12 — Session 19: the htmx fragment-swap pass (§4i's last deferral closed)

**Decision, made while implementing rather than assumed beforehand**
- The original deferral (session 13) worried that htmx swaps would need
  server-side `HX-Request` branching — a route change outside this pass's
  "templates only" rule. Turned out not to be true: htmx already follows a
  redirect response itself, exactly like a browser does, before handing the
  final body to `hx-select`. So every mutating Till form keeps its existing
  `method="post" action="..."` (untouched fallback) and gains
  `hx-post="<same url>" hx-select="#till-body" hx-target="#till-body"
  hx-swap="outerHTML"`. The view function is never touched and cannot tell the
  difference. Recorded here because the original worry was wrong, not because
  the plan changed on request.

**Done**
- `templates/till/till.html` — `id="till-body"` wraps the cart + summary
  columns; every mutating form (add/scan, stepper ±, remove, set weight, set
  amount, clear, name-this-till, provisional-create) got the four `hx-*`
  attributes above. Checkout's form deliberately did **not** — it stays a real
  navigation to Sale Complete, a distinct "moment" (Design System's own
  reasoning, §10.3).
- Scan-field focus restored after every swap: `id="scan-input"` on the field,
  and a small script listens for `htmx:afterSwap` on `#till-body` and refocuses
  it — the same "cursor returns to the scan field" promise ADR-0011 §1 already
  made for bulk entry, now honoured for the Till too.
- **Verified in a real browser, not asserted.** Added `puppeteer-core` as a dev
  dependency (drives the system Chrome directly, no bundled browser download)
  and wrote three scripts against a live dev server:
  1. Add a sealed product, click "+" three times, remove the line — asserted
     `framenavigated` fired **zero** times across the whole sequence, the
     stepper's displayed quantity was correct at each step (1 → 4), and the
     scan field held focus and was cleared after every swap.
  2. Add a loose product (opens straight into the weight/amount Alpine control,
     per the §4b design), type a weight, submit — same zero-navigation proof,
     plus the row correctly collapsed to show "1.5 kg" and stopped needing a
     weight.
  3. A full cash checkout — confirmed this path still performs a **real**
     navigation to `/till/complete/<id>` with a "Sale complete" heading, proving
     the one deliberately-excluded form was not swept up by mistake.
- `ruff` clean; **242 tests pass, 95% coverage** — the Flask test client never
  executes JS, so the existing route-level test suite was unaffected by design;
  the interaction behaviour itself was proven by the puppeteer scripts above,
  not by pytest.

**Phase 3.5's §4i tracker is now fully closed.** One step remains before Phase 4:
the design-DoD side-by-side against all 9 reference screenshots.

### 2026-09-12 — Session 18: Phase 3.5 — the landing page (§4i tracker complete)

**Done (templates + `input.css` only — no route changes)**
- **`placeholder.html`** — considered and rejected redirecting an authenticated
  visit straight to the Till (the Design System has no separate "home" screen;
  the rail is the way in). Chose the smaller, safer move: restyle what exists
  rather than change `routes/main.py`'s behaviour, consistent with this pass's
  own rule. Authenticated: a "Welcome back, {name}" heading and three tile
  cards (Till/Stock/Refunds, each with its section's icon and tint colour) as a
  calmer alternative to the old bullet list. Anonymous: a plain "Sukoon" heading
  and a "Sign in" button — unchanged behaviour, just styled.
- Deliberately kept a literal, contiguous "Sukoon" text node on the page (not
  just inside spans split for the wordmark treatment) — the Phase 0 required
  smoke test (`test_app_boots_and_serves_placeholder`) greps the raw response
  body for `b"sukoon"`, and a split wordmark would have silently broken it.
  Ran the test rather than assumed.
- `ruff` clean; **242 tests pass, 95% coverage** — unchanged.

**Every screen in the §4i tracker is now converted.** Two items remain to close
Phase 3.5: the deferred htmx pass, and the final design-DoD side-by-side.

### 2026-09-12 — Session 17: Phase 3.5 — Refunds converted (resolves O-7's pixels)

**Done (templates + `input.css` only — routes/services untouched)**
- **`refunds/find.html`** — a search card (matches the Till/Stock scan-field
  pattern), the found sale as a summary row with a status pill and "Start a
  refund" CTA. Dropped a redundant inline "no sale found" message that
  duplicated the route's existing flash.
- **`refunds/sale.html`** — the refund-line table restyled (`panel`/`table`),
  status pills on both the sale and its existing refunds (amber
  `pending_approval`, teal `approved`, coral `rejected`/`out`, matching the
  Stock bar's colour vocabulary). Added a **live per-line refund-amount preview**
  (`≈ Rs …`, Alpine, client-side estimate only) that wasn't in the functional
  version at all — the cashier previously got no feedback on the refund amount
  before submitting. `refund_service` stays the only authority on the real figure.
- **`refunds/pending.html`** — each pending refund as a panel: total + method
  pill, reason, a sunk-background line-item breakdown with restock/damaged pills,
  the step-up password field and Approve/Reject actions.
- No reference screenshot exists for Refunds (O-7's design gap was always
  policy + data model, resolved at the Phase 3 gate — ADR-0020; the pixels were
  the remaining half). Built on the established card/panel/pill/field vocabulary
  per ADR-0006 rule 4, not a literal mock recreation.
- Verified with real screenshots: seeded a real sale and a real pending refund,
  walked find → sale → pending as both a Cashier and an Admin. No bugs found
  this round — the discipline from the last two sessions (screenshot before
  calling it done) held up with a clean pass.
- `ruff` clean; **242 tests pass, 95% coverage** — unchanged, confirming the
  templates-only rule held.

**Next:** `placeholder.html`, then the deferred htmx pass, then the full
design-DoD side-by-side (§4i) — the last items before Phase 4.

### 2026-09-12 — Session 16: Phase 3.5 — Stock converted (Figures 3, 7)

**Done (templates + `input.css` only — routes/services untouched)**
- **Stock list** (`stock/list.html`, Figure 3): the 4 stat cards (catalog size,
  stock value, needs attention, out of stock), the search/category/needs-completing
  filter row, Add product / Bulk entry / Categories actions, and a real **labelled
  stock-level bar** per row. The bar's fill is a display-only read of the same
  `compute_stock_status` result already computed — never a second source of truth:
  full/teal with no threshold set, scaled to 2x the threshold when one exists, and
  **always empty at zero stock regardless of threshold** (a real bug caught by
  screenshot review: the first version showed a full coral bar for an out-of-stock
  item with no threshold configured — an empty product looking "full" red is worse
  than no bar at all). Pure Jinja arithmetic, no Python touched.
- **Product detail** (`stock/product_detail.html`): stat-card info row, and the
  **Add Stock modal** (Figure 7) as a real `<dialog>` — the segmented Stock in /
  Stock out / Correct count control, a live "new stock level" preview (Alpine,
  echoing — not replacing — `apply_stock_movement`'s authoritative arithmetic on
  submit), barcode list/assign/label-sheet sections, movements table. Fixed a
  second real bug here: `class="capitalize"` on `stock_in` rendered "Stock_in"
  (CSS capitalize doesn't treat `_` as a word boundary) — now
  `.replace('_', ' ')` first, so "Stock in".
- **Product form, bulk entry, categories**: no reference screenshot for these
  (ADR-0006 rule 4 — the established `card`/`field`/`label`/`btn` vocabulary,
  applied consistently, not invented per screen).
- `input.css`: `.stat-card`/`.stat-label`/`.stat-value`/`.stat-sub`,
  `.stock-bar-track`/`.stock-bar-fill`, and `dialog.modal` (+ `::backdrop`,
  Design System §4.5 — Surface white, 26px radius, ink at 40% opacity). Checkboxes
  across Stock get `accent-teal` for brand consistency (a native-control detail
  noticed in the categories screenshot).
- Verified with real headless-Chrome screenshots at every step, including forcing
  the `<dialog open>` attribute to inspect the modal's contents without scripting a
  real click. One tooling detour worth recording: an early screenshot round
  silently rendered fully unstyled — not a CSS bug, but Chrome's `ERR_UNSAFE_PORT`
  silently blocking the dev server's port (5060, one of Chrome's blocklisted
  ports); moving to a different port fixed it.
- `ruff` clean; **242 tests pass, 95% coverage** — unchanged, confirming the
  templates-only rule held.

**Next:** Refunds (O-7 pixels), §4i.

### 2026-09-12 — Session 15: till terminal identification (ADR-0023)

**Decision**
- Client asked for "multiple tills." Put to them as a scoped question since it
  touches the long-open **O-8** and the architecture already supports concurrent
  terminals by design (ADR-0001 LAN/browser model; Phase 3's atomic invoice
  numbering and guarded stock updates already proven safe under real concurrency).
  They chose the narrowest option: **identify which till rang up each sale.**
  [ADR-0023](adr/0023-till-terminal-identification.md) — a till's name lives in a
  long-lived cookie (a property of the physical PC/browser, not of whoever is
  logged in — rejected asking at login, and rejected server-side config since one
  Flask process serves every terminal). Resolves O-8's labelling half; live
  registration/health-status stays open, explicitly not built.

**Done (real routes + service wiring — outside Phase 3.5's templates-only rule,
by design, since this is a Phase 3 functional addendum, not a restyle)**
- `routes/till.py` — `_terminal_label()` reads the `sukoon_terminal` cookie;
  `POST /till/terminal` sets/renames it (a blank label is ignored, never
  overwrites); `index()` and `checkout()` thread it through.
  `sales_service.record_sale(terminal_label=...)` has accepted this since Phase 1
  (`sale.terminal_label`, frozen, always `NULL` until today) — no migration.
- `services/receipts/receipt.py` — `ReceiptData.terminal_label`; `build_receipt`
  copies it from the sale; `receipt_body` shows a "Till" row when present — one
  change, both the ESC/POS and PDF renderers pick it up since they share the
  layout.
- `templates/till/till.html` — a one-time "Name this till" card when unset;
  once set, a small pill + inline rename (Alpine `x-data`), consistent with the
  loose-row pill pattern from session 14.
- `templates/till/complete.html` — the till's name appended to the invoice line.
- Verified visually (screenshot before and after naming) — caught and fixed a
  real icon collision this way: the till pill first reused the Stock rail's box
  icon, confusing at a glance; swapped for a monitor icon.
- `tests/integration/test_till.py` (+6), `test_receipts.py` (+1). `ruff` clean;
  **242 tests pass, 95% coverage**.

**Open / next:** back to Phase 3.5 — Stock is next (§4i).

### 2026-09-11 — Session 14: Phase 3.5 — Till + Sale Complete converted

**Done (templates + `input.css` only — no route or service changes)**
- **Till (`till/till.html`, Figure 2):** two-column layout — scan field, cart
  cards, summary/payment panel — against the prototype's literal spacing/shadow
  values. Sealed-pack rows keep the stepper untouched. Loose rows implement the
  §4b design exactly: a fresh/unweighed line opens by default in the amber
  "needs weight" state with the segmented **Weight (kg) / Amount (Rs)** toggle
  (Alpine `x-data` per row — `mode`, and `weight`/`amount` with `get approxRs()`
  / `get approxKg()` computed getters for the live `≈` preview); once set, the
  row collapses to a compact value pill, tap to reopen. Payment is three
  equal-weight pills with an Alpine active state; cash mode adds the
  received-amount field, Exact/round-number quick buttons, and a live "change to
  return" preview — all client-side convenience over the same server-authoritative
  total, nothing here changes what gets submitted or how `checkout` computes.
- **Sale Complete (`till/complete.html`, Figure 8):** full-bleed radial wash,
  checkmark, change figure, and the **real O-9 auto-advance ring** — an Alpine
  countdown (`seconds`, `cancelled`, a 1s `setInterval`) draining an SVG ring
  around "Start next sale" over 8 seconds, cancelled by any keypress or click
  and by interacting with the receipt buttons; a `<noscript>` meta-refresh is
  the no-JS fallback. Receipt outcome shown as a pill (printed / printer
  unavailable) with PDF and "print again" actions.
- `[x-cloak] { display: none !important; }` added to `input.css` (Alpine-hidden
  elements no longer flash visible before Alpine mounts).
- **Verified visually, not just by markup review:** built a real cart (sealed +
  two loose lines, one left deliberately unweighed) against the actual dev
  server via a small script (login, add-to-cart, set-weight over HTTP), and
  took real headless-Chrome screenshots of both the Till (mid-flow, showing the
  needs-weight and filled loose states together) and Sale Complete. Both sent
  to the client. Caught and fixed one real bug this way: the countdown ring's
  `stroke-dashoffset` formula had time backwards (filling instead of draining) —
  wrong on markup review alone, visible immediately once rendered.
- `ruff` clean; **235 tests still pass** — confirms the "templates only" rule
  held (no Python behaviour touched this session).

**Deliberately deferred (recorded in §4i, not silently skipped):** true htmx
fragment-swapping for cart mutations (Design System §10.3). Alpine covers the
client-side polish instead; the swap pass needs route-level response handling
and real browser interaction testing, so it's split out as its own step.

### 2026-09-11 — Session 13: Phase 3 signed off; Phase 3.5 visual pass — toolchain + shell + Login

**Sign-off**
- **Client approved the Phase 3 functional DoD (§4h)** and directed that the
  ADR-0022 visual pass begin. Phase 3 (POS & Billing) is functionally complete.

**Done (Phase 3.5 — templates & static assets only, no route/service changes)**
- **Front-end toolchain** (build-time only; `node_modules/` gitignored):
  `package.json` (`tailwindcss`, `alpinejs`, `htmx.org`, `@fontsource/inter` as
  dev deps), `tailwind.config.js` (Design System §10.2 token palette + the
  prototype's literal radius/shadow values — ADR-0006), `sukoon/static/css/input.css`
  with an `@layer components` layer, `scripts/build_css.sh` + `npm run build:css`.
  The **compiled `sukoon/static/css/tailwind.css` is committed** (Dev Spec §5.1 —
  no Node ships in the installer).
- **Assets bundled locally, no CDN** (Design System §10.1): Inter 400–800 Latin
  subset as **woff2** in `static/fonts/` (closes the §4 woff-vs-woff2 issue);
  Alpine 3 + htmx 1.9 vendored to `static/js/`.
- **`base.html`** rebuilt as the real app shell — a persistent 78px nav rail
  (Till / Stock / Refunds + sign-out) and a 72px top bar with the user chip
  (Design System §5). Full-bleed "moment" screens (Login, Sale Complete) opt out.
- **Login (Figure 1)** converted: radial calm-wash background, staff avatar row
  (route now passes active users + a time-of-day greeting), Alpine avatar→password
  reveal (`x-data`/`x-show`/`x-transition`, §10.4), "or type your name" fallback.
  The ADR-0008 password-for-PIN deviation is kept and re-noted in the template.
- `ruff` clean; **235 tests pass** (unchanged — this session changed no Python
  behaviour, only `routes/auth.py`'s render context and templates).

**Next:** §4i tracker — Till + Sale Complete, then Stock, then Refunds.

### 2026-09-11 — Session 12: ESC/POS receipts + PDF fallback — Phase 3 functionally complete

**Done**
- `services/receipts/receipt.py` (no Flask) — `ReceiptData` + `build_receipt(sale)`
  (shop name/contact from `setting`, defaults to "Al-Rehman General Store"),
  `receipt_body` (one aligned-text layout both renderers share, so the printed and
  PDF receipts say the same thing), `render_escpos` (ESC/POS bytes via a Dummy
  device — pure), `render_pdf` (80 mm ReportLab roll).
- `services/receipts/printer.py` — printer config from `setting`
  (`receipt.printer.kind` none|network|usb|serial|file, host/port/timeout/…);
  `send(bytes)` raises `PrinterUnavailable` for every failure mode (no printer,
  bad address, refused, missing backend, timeout).
- `services/receipts/service.py` — `issue_receipt(sale) -> ReceiptOutcome`: tries
  the printer, falls back to "offer the PDF" on any problem, **never raises**
  (it runs after the sale commits — ADR-0003 §6). `receipt_pdf(sale)` serves the
  PDF on demand, nothing stored.
- `routes/till.py` — `checkout` calls `issue_receipt` post-commit; `complete`
  shows the outcome + a PDF link + "Print again"; `GET /till/receipt/<id>.pdf`,
  `POST /till/receipt/<id>/reprint`.
- Dep: `python-escpos==3.1` (requirements.txt, Phase 3 section).
- `tests/integration/test_receipts.py` — 15 tests (content, ESC/POS bytes, PDF,
  the printer decision incl. an unreachable network printer and a working `file`
  printer, never-raises, and the till route). `ruff` clean; **235 tests pass,
  95% coverage**.

**Phase 3 is functionally complete.** DoD presented in §4h, awaiting client
sign-off. Next: ADR-0022 Phase 3.5 visual pass.

### 2026-09-11 — Session 11: the refund flow (ADR-0020)

**Done**
- **`models/refund.py`** — `Refund` (sale_id, total_paisa, method
  cash|credit_ledger|card, reason non-blank CHECK, status, initiated_by /
  approved_by, resolved_at) and `RefundItem` (sale_item_id, quantity_milli > 0,
  line_total_paisa, `restock` default true). Registered in `models/__init__`.
- **Migration `58f3a01f76d8`** — the first since the Phase 1 freeze. Autogenerated,
  reviewed, up→down→up verified through the real `flask db` CLI. `test_migration`'s
  expected-table set updated.
- **`services/refund_service.py`** (no Flask):
  - `refundable_quantity_milli` — sold minus approved *and* pending (a pending
    refund reserves its quantity).
  - `initiate_refund` — validates every line (belongs to the sale, > 0, ≤
    refundable; a `manual_amount` line is whole-or-nothing and refunds its exact
    `line_total_paisa` per ADR-0007; others round half-up at the line), writes a
    `pending_approval` `Refund` + items, **moves nothing**.
  - `approve_refund` — one transaction: `apply_stock_movement('refund',
    commit=False)` for each line with `restock` (skips damaged), a negative
    `credit_ledger_entry` + balance update for a credit sale, `refund.status =
    approved`, and `sale.status` → `partially_refunded` / `refunded`. A failure
    rolls it all back and the refund stays pending (tested with a monkeypatched
    failure).
  - `reject_refund`, `list_pending`, `refunds_for_sale`.
- **`routes/refunds.py`** + `templates/refunds/` — `/refunds/find` (by invoice),
  `/refunds/sale/<id>` (the initiate form, per-line qty + restock + reason),
  `/refunds` POST (`sale.refund_initiate`), `/refunds/pending`, approve
  (`sale.refund` + `require_step_up`), reject. Blueprint registered; "Refunds"
  in the header.
- `tests/integration/test_refunds.py` — 20 tests. `ruff` clean; **219 tests pass,
  95% coverage** (refund_service 98%).

**Open (last Phase 3 piece)**
- ESC/POS receipt + PDF fallback (`services/receipts/`).

### 2026-09-11 — Session 10 (cont.): visual-pass scheduling decided

- **[ADR-0022](adr/0022-dedicated-visual-pass.md) Accepted.** Dev Spec §5.1 says
  style-as-you-go with no separate phase; Phases 1–3 deviated (functional HTML).
  Client decided: finish Phase 3 functional, then **one dedicated visual pass
  ("Phase 3.5")** converts every template to the Design System and compiles
  `tailwind.css`, before Phase 4. The design DoD for Phases 1–3 is met at the
  close of that pass. Recorded in §4b.

### 2026-09-11 — Session 10: the Till (cart, payment, Sale Complete)

**Done**
- `routes/till.py` (`/till`, thin per ADR-0003 §2) — the cart lives in the signed
  session; the route marshals session rows ↔ `sales_service.CartLine` and renders.
  - `add` — resolves a scan/typed fragment via `inv.resolve_barcode` then a unique
    name/SKU match; sealed pack → one row per product, stepper bumps on re-add;
    loose → a fresh row with **no quantity** ("needs weight").
  - `update_line` — stepper inc/dec (drops the row at zero), `set_weight`,
    `set_amount` (whole rupees; weight derived via `pricing.compute_quantity_from_amount`),
    `remove`.
  - `checkout` — blocks an empty or unweighed cart, calls `record_sale`, clears the
    cart, redirects to Sale Complete. `SaleError` / `InventoryError` → flash.
  - `complete` — the invoice, change, and line items.
- `sales_service.summarize_cart` — pure; line totals + subtotal + `ready` (false
  while any loose line is unweighed) + `unweighed_count`. `CartLine.quantity_milli`
  is now `int | None`.
- `templates/till/till.html`, `till/complete.html` — functional HTML (§4b Phase 3
  UI deviations). Sale Complete uses an 8-second `meta refresh` as the O-9 ring's
  stand-in.
- Till blueprint registered; "Till" added to the header and the landing page.
- `tests/integration/test_till.py` — 23 tests (cart building, stepper, loose
  needs-weight + blocked checkout, by-weight / by-amount entry, barcode & name
  resolution, cash / card / credit checkout, insufficient-stock block, the
  complete page).
- `ruff` clean; **199 tests pass, 95% coverage** (till.py 91%).

**Then (same session)**
- **Provisional-create at the till** (ADR-0011 §2 / O-16): an unknown scanned code
  offers inline creation for anyone with `product.create_provisional` (Cashier
  included) — `POST /till/new`, name + price only so it is always provisional,
  barcode assigned, dropped in the cart, listed under "Needs completing". 3 tests.

**Deferred (Phase 3, still open)**
- The `refund` / `refund_item` migration + refund service (ADR-0020).
- ESC/POS receipt + PDF fallback (`services/receipts/`).

### 2026-09-11 — Session 9: Phase 3 sale-transaction core

**Done (build — services only, no routes/UI yet)**
- `services/invoicing.py` — **pure** (ADR-0003 §3): `format_invoice_number`, and
  `compute_next_counter` (the yearly-reset arithmetic — same year advances, new
  year resets to 1; a quiet year still rolls over on its first sale).
- `services/pricing.py` — **pure**: `compute_line_total_from_quantity` (delegates
  to `money`), `compute_quantity_from_amount` (weight from a typed amount),
  `line_total_paisa_for` (manual_amount → the typed rupees, authoritative),
  `cart_subtotal_paisa`.
- `services/sales_service.py`:
  - `claim_invoice_number` — one atomic `UPDATE invoice_counter … RETURNING` with
    a `CASE` for the year reset. Race-safe: verified by a 50-thread on-disk WAL
    test, no duplicates, no gaps. Does not commit (the caller owns the txn).
  - `record_sale` — sale + `sale_item` rows + per-line stock deduction +
    (credit only) a `credit_sale` ledger entry and balance update, all in **one**
    commit. Guards: empty cart, unknown payment method / quantity source, zero
    quantity, sealed-pack fractional or by-amount, non-whole-rupee typed amount,
    cash tendered < total, credit with a missing customer. A failure anywhere
    rolls the whole thing back **including the claimed invoice number** (tested).
- `inventory_service.apply_stock_movement`:
  - new `commit=False` so `sales_service` folds deductions into the sale txn.
  - the in/out/sale/refund path is now a single **guarded relative**
    `UPDATE … RETURNING` (`WHERE stock + delta >= 0`) — no more read-in-Python
    then write-absolute, so concurrent sales of one product can't lose an update
    (tested, 30 threads). `correction` still writes an absolute level (rare manual
    action — noted).
- `app.py` — `PRAGMA busy_timeout=5000`; `create_app(config_overrides=...)` for
  the on-disk concurrency fixture.
- `seed.py` — `seed_invoice_counter()` (reference data, always run by `seed_all`).
- `ruff` clean; **176 tests pass, 95% coverage** (sales_service 100%).

**Decisions**
- [ADR-0021](adr/0021-invoicing-module-purity.md) (Accepted) — ADR-0003's module
  list said `invoicing.py` is "pure … + atomic allocation", self-contradictory
  (pure = no I/O). Rule 3 wins: `invoicing.py` stays pure, the atomic DB claim
  lives in `sales_service.claim_invoice_number`.
- **Credit-limit enforcement (ADR-0014) is not in `record_sale`** — it's Phase 4.
  A credit sale currently posts to the ledger with no limit check.

**Open / next**
- The Till routes + templates (`routes/till.py`) — cart state, scan/search →
  cart, the loose-goods row (§4b design), payment wired to `record_sale`, Sale
  Complete with the auto-advance ring. Then the `refund` migration + service
  (ADR-0020), then receipts.

### 2026-09-11 — Session 8: Phase 3 gate closed; money helpers; Till design (O-11, O-9)

**The gate (§4g)**
- Put the four Phase 3 gate questions to the client (discounts, refund authority,
  refund mechanics, `catalog.manage`/`stock.adjust`). Answers recorded in §4g and
  in [ADR-0020](adr/0020-phase-3-refund-and-discount-policy.md), written and Accepted.
- **Discounts:** confirmed none in v1 — no build.
- **Refunds:** Cashier initiates → Admin approves with step-up. Original invoice
  required, partial refunds allowed, auto-restock (+ per-line damaged flag),
  credit-sale refunds reverse the ledger. This **refines ADR-0008 §4** (was
  "Admin only") — recorded, not silently overridden. Resolves **O-7** (policy +
  data model; the screen's pixels stay deferred with the rest of the UI).
- **New schema:** `refund` + `refund_item` tables → a **new migration** in Phase 3,
  the first since the Phase 1 freeze. Shape proposed in ADR-0020 for the client's
  review; Phase 3's DoD is the checkpoint, not a further gate.
- **`catalog.manage` / `stock.adjust`:** stay coarse, Admin-only, no step-up.
  Closes the ADR-0019 open item.

**Done (build)**
- `services/money.py` — the ADR-0007 rupee-boundary rule in one pure place:
  `round_paisa_to_rupee` (half-up, symmetric about zero so a refund mirrors its
  sale), `is_whole_rupee`, `line_total_for_quantity` (single half-up step, no
  intermediate paisa rounding). No Flask, no DB.
- `tests/pure/test_money.py` — the ADR-0007 boundary matrix (0/1/49/50/51/99/100/
  149/150), negative symmetry, "output is always a whole rupee" over a range, and
  line-total rounding. 29 new tests.
- `services/permissions.py` — `sale.refund_initiate` added (Cashier + Admin);
  `sale.refund` description clarified to "approve or reject". Seed is dict-driven,
  no seed code change; `flask seed` picks it up.
- `ruff` clean; **140 tests pass; 95% coverage** (money.py 100%).

**Done (design)**
- Resolved **O-11** and **O-9** with the client (four interaction questions), then
  mocked them up matching the prototype's exact CSS values. Working files in
  `docs/design/drafts/till-fractional-cart/` (`Main` / `LooseRow` / `SaleComplete`
  `.dc.html` + `canvas.json`), published as an Artifact.
- **O-11:** inline-expanding loose-goods row — two-segment Weight/Amount toggle, one
  input, live `≈` preview, amber "needs weight" state that blocks checkout. §4b.
- **O-9:** ~8s cancellable auto-advance ring on "Start next sale". §4b.

**Open / next**
- Phase 3 build. Till UI now unblocked. Build order in §1 Next action.
- Design-independent first steps: atomic race-safe invoice numbering
  (`invoice_counter`, yearly reset per ADR-0016), sale + stock-deduction in one
  transaction, then the `refund`/`refund_item` migration + refund service (ADR-0020).
- Non-blocking carryovers: O-8, O-10, O-12, O-18, O-20. LICENSE owner-name
  placeholder still open.

### 2026-09-10 — Session 7: Phase 2 built (Inventory & Product Management)

**Decisions taken (via client Q&A, then ADRs)**
- **O-17 resolved** — the shop does use its own product codes. SKUs auto-generate,
  category-prefixed (`OIL-5021` style), editable. → [ADR-0018](adr/0018-product-identity-codes.md).
- **Generated barcodes** are Code 128 with an `SK-` prefix (never collides with a
  real EAN-13; every 1D scanner reads it). → ADR-0018.
- **Contradiction found and flagged:** ADR-0008 §4 said "creating/deleting a
  product" and "stock-in/out" were deferred to the Phase 3 gate, but the spec
  builds them in Phase 2 with no gate. Client chose: Admin-only now
  (`catalog.manage` + `stock.adjust`), finer taxonomy + step-up question still goes
  to the Phase 3 gate. → [ADR-0019](adr/0019-phase-2-authorization.md).
- Two module-list additions beyond the Phase-0-frozen ADR-0003 tree, recorded in
  §4b: `services/receipts/labels.py` and `services/settings_service.py`.

**Done**
- `inventory_service.py` — category/product CRUD, SKU allocation, provisional
  derivation (ADR-0012), soft-vs-hard delete, search (name/SKU/barcode),
  `apply_stock_movement` (in/out/correction/sale/refund, negative-stock guard,
  fractional guard, full audit row), `compute_stock_status` + `low_stock_products`
  at the exact boundary, `catalog_summary`, the barcode resolver chain, assign /
  generate / deactivate barcode. No Flask import (enforced by the boundary test).
- `services/receipts/labels.py` — Code 128 PNGs (`python-barcode` + Pillow) and the
  A4 label-sheet PDF (ReportLab); geometry from `setting` keys with defaults.
- `services/settings_service.py` — typed `setting` KV accessor.
- `routes/stock.py` + templates — Stock list w/ summary + filters, product detail
  (with adjust / barcode / label forms), product form, bulk entry, category
  management. `catalog.manage` / `stock.adjust` gating; sell-price change and
  price-override barcode require step-up (`require_step_up` helper added to guards).
- `permissions.py` + seed updated with the two new codes (Admin-only).
- **No migration** — every table was already in the frozen ADR-0016 schema.
- Deps: `python-barcode`, `Pillow`, `reportlab`.
- `ruff` clean; **111 tests pass; 95% coverage** (inventory_service 94%, labels 94%).

**Sign-off**
- **Phase 2 DoD (§4f) approved by the client on 2026-09-10.** Phase 3 may begin.

**Open / next**
- Phase 3 — POS & Billing. Carries a STOP AND ASK gate (discount + refund policy)
  plus the ADR-0019 follow-up (confirm/split `catalog.manage` / `stock.adjust`).
- Non-blocking carryovers: O-7, O-8, O-9, O-10, O-11, O-12, O-18, O-20. LICENSE
  owner-name placeholder still open.

### 2026-09-10 — Session 6: Phase 1 built (Core Data Model & Auth)

**Done**
- **Models.** All 15 ADR-0016 tables as SQLAlchemy 2.0 typed models under
  `sukoon/models/`, split by area (`user`, `catalog`, `inventory`, `customer`,
  `sales`, `khata`, `notifications`, `system`), shape-and-constraints only per
  ADR-0003. Flask-Login's interface is implemented directly on `User` so
  `models/` needs no `flask_login` import.
- **Migration.** Flask-Migrate/Alembic set up; `migrations/` committed. Initial
  migration autogenerated from the models and verified **up → down → up from an
  empty database** — driven through the real `flask db` CLI in a subprocess
  (`tests/integration/test_migration.py`), which also proves the "no manual
  steps" DoD claim.
- **Auth (ADR-0008).** Password login/logout, Flask-Login sessions, Werkzeug
  hashing. `services/auth_service.py` holds every decision and imports no Flask
  (mechanically enforced by `tests/pure/test_module_boundaries.py`). Brute-force
  lockout with a pure, boundary-tested `compute_lockout`. `routes/guards.py`
  `permission_required` decorator → real server-side 403; `routes/admin.py`
  ships one permission-guarded probe route as the enforcement seam.
- **Permissions.** `services/permissions.py` — the six confirmed v1 codes and the
  role split. `sukoon/seed.py` + `flask seed` write them (idempotent) plus
  optional dev users and a sample catalogue; passwords come from the environment.
- **ADR-0017** written and Accepted: records the parameters ADR-0008 left open
  (permission catalogue, lockout defaults, session lifetime, name-or-initials
  login) and the two schema-level implementation choices flagged for the freeze
  gate (`role_permission` surrogate PK, model-level CHECKs).
- `ruff` clean; **40 tests pass; 99% coverage** (business-logic modules 100%).
- README, `.env.example` updated (migration + seed steps, auth env vars).

**Sign-off**
- **Phase 1 STOP AND ASK gate (§4e) closed** — client approved the frozen schema
  (the 15 models + the ADR-0017 §5–6 implementation additions) on 2026-09-10,
  without amendment. Phase 2 may begin.

**Open / next**
- Phase 2 (Inventory & Product Management) is next. Seed the deferred
  product/stock permission codes (§4) as its first step.
- Non-blocking Phase-0 carryovers unchanged: O-7, O-8, O-9, O-10, O-11, O-12,
  O-17, O-18, O-20. The LICENSE owner-name placeholder (session 5) is still open.

### 2026-09-10 — Session 5: pre-GitHub-push audit

Requested by the client before pushing publicly, for review by their senior.
This is repository-hygiene work, not a product/architecture decision, so
recorded here rather than as a new ADR.

**Audit performed**
- Scanned the **entire git history**, not just the working tree, for anything
  that shouldn't be public: `.env` has never been committed; no API keys,
  passwords, or private-key material appear in any diff, ever. Confirmed clean.
- Checked actual repository size for GitHub: `.git` is 3.5 MB despite 51 MB of
  working-tree PNGs — the design mockups compress very well. Not a concern.
- Checked commit author identity (`abdullah <99gondalabdullah@gmail.com>`, the
  client's real email) and confirmed with the client this is acceptable to be
  public, along with the client/shop-identifying details already present
  throughout `docs/` (Al-Rehman General Store, Mr. Abdullah, AsCode Solution).

**Decisions, confirmed by the client**
- Repo will be **public**. Client/shop details stay as they are; no redaction.
- **No Dockerfile.** Recommended against one: ADR-0001 deliberately chose an
  offline Windows desktop install over any containerized deployment model, and
  a Dockerfile would imply a deployment path that contradicts that. The
  existing three-command venv setup already gets a reviewer running in under a
  minute, so the narrower "convenience for review" case didn't clear its cost
  either.

**Done**
- `.gitignore`: added `.vscode/`, `.idea/`, `*.swp` (gap found during audit,
  harmless either way).
- `.gitattributes`: added, normalising line endings to LF — relevant given
  development happens cross-platform ahead of a Windows delivery target.
- `LICENSE`: proprietary, all-rights-reserved notice, since the repo is public
  but explicitly not open source. **Left a placeholder for the owner name** —
  genuinely unclear whether that should be the client's personal name or
  "AsCode Solution" as a company, and guessing felt worse than asking.
- `README.md`: substantially rewritten. It was setup-instructions only; it now
  opens with what the project is, states current phase status, and — the part
  that actually matters for a reviewing senior — points explicitly at
  `context.md` and `docs/adr/` as the real material to look at, not the Phase 0
  skeleton code.
- `.github/workflows/ci.yml`: a minimal GitHub Actions workflow running exactly
  `scripts/run_tests.sh`'s checks (ruff + pytest + coverage) on every push and
  PR to `main`. Validated as parseable YAML before committing.
- Re-ran the full test suite after all changes; still green, unaffected.

**Open / next**
- **The LICENSE placeholder needs a real name filled in before this is fully
  correct** — flagged to the client directly, not resolved here.
- Everything else from Phase 0's completion still applies unchanged; Phase 1
  is next.

### 2026-09-10 — Session 4: Phase 0 scaffolding, and Phase 0 complete

**Done**
- Built the repo skeleton exactly per ADR-0003: `sukoon/{models,services,routes,
  templates,static,jobs}/`, `config.py`, `logging_config.py`, `extensions.py`
  (stub), `app.py` (factory + one placeholder route), `tests/{pure,integration}/`.
- `requirements.txt` / `requirements-dev.txt` (intentionally scoped to what Phase 0
  needs, not the full ADR-0001 stack — later phases add their own packages as they
  start, rather than pinning versions months before they're used).
- `.env.example`, `pyproject.toml` (tool config only, no `[project]` table),
  `scripts/run_tests.sh`, `README.md` with real setup steps.
- Created the venv, installed dependencies, ran `ruff check` (clean) and `pytest`
  (2 passed) in the working copy.
- **Independently re-verified the "clean checkout" claim**, rather than trust the
  working copy: copied the tree to a scratch directory, deleted `.venv`, `.git`,
  `.env`, logs, and every cache, followed `README.md` verbatim, and confirmed both
  the test suite and a real `flask run` (curled for an actual HTTP 200, not just
  the test client) passed from that independent copy.
- Found and fixed a real gap during that verification: `.gitignore` did not cover
  `logs/` or `.ruff_cache/`. Both would have been committable had this not been
  caught before staging.
- Phase 0's full Definition of Done recorded as verified in 4d, with what was
  actually run against each item, not just a checkmark.

**Open / next**
- Phase 0 is complete. Phase 1 (Core Data Model & Auth) begins next session:
  SQLAlchemy models per ADR-0016, the first Alembic migration, password-based auth
  per ADR-0008.
- Non-blocking items carried forward unchanged: O-7, O-8, O-9, O-10, O-11, O-12,
  O-17, O-18, O-20.

### 2026-09-10 — Session 3 (continued): Phase 0 STOP AND ASK gate closed

**Done**
- Client reviewed and confirmed ADR-0016 (schema), ADR-0001 (stack), and ADR-0003
  (module boundaries) without amendment. All three flipped from Proposed to
  Accepted.
- One follow-up question, raised during my own re-read of ADR-0016 rather than by
  the client: whether the invoice counter resets each year or counts continuously.
  Confirmed this did not need a fresh grill-with-docs invocation — a display
  convention, not a new design area. Recommended and recorded a yearly reset,
  matching the prototype's own number format, as an addendum to ADR-0016.
- Explicitly noted for the client's benefit that a fresh `/grill-with-docs`
  invocation *will* be needed at Phase 5 (WhatsApp) and Phase 7 (Windows
  packaging), per Development Specification 1 — not before.
- The Phase 0 STOP AND ASK gate (4c) is now recorded closed.

**Open / next**
- Phase 0's mechanical steps have not started: repo skeleton, virtualenv, base Flask
  app, environment-based config, logging, pytest scaffold, smoke test. This is the
  first actual code in the project.
- Non-blocking items carried forward unchanged from the prior session: O-7, O-8,
  O-9, O-10, O-11, O-12, O-17, O-18, O-20.

### 2026-09-10 — Session 3: closing the grill, consolidating the schema

**Done**
- Resolved O-3 (tax): prices already include tax, system computes nothing.
  `sale.tax_paisa` retained fixed at zero, same treatment as discount. Addendum to
  ADR-0008.
- Resolved O-19 in the prior session's thread properly: consolidated all schema
  amendments (ADR-0004, 0007, 0008, 0009, 0011, 0012, 0013, 0014, 0015) into
  [ADR-0016](adr/0016-consolidated-data-model.md), a single current-state schema.
  ADR-0002 marked Superseded, body left untouched as history.
- Found and closed three fields referenced only in prior ADRs' prose, never
  formalised as columns: `product.created_by_user_id` (ADR-0011),
  `credit_ledger_entry.override_authorised_by_user_id` (ADR-0014), and
  `notification_queue.notification_type` missing its third value (ADR-0015). Named
  explicitly as gaps found during consolidation, not silently patched in.
- Added an explicit §4c STOP AND ASK section presenting the schema (0016), module
  list (0003), and stack (0001) for sign-off, per Phase 0's own closing gate —
  rather than self-reporting these as done.

**Found and reported**
- ADR-0001 and ADR-0003 were never independently stress-tested this session — every
  question raised was about the data model, not the stack or module boundaries.
  Stated plainly in §4c rather than silently marking them Accepted by default.

**Open / next**
- Awaiting human confirmation on ADR-0016, 0001, 0003.
- Non-blocking items carried forward: O-7 (refund screen undesigned), O-8
  (second-terminal mock), O-9 (auto-advance), O-10 (Insights date range), O-11
  (fractional cart component undesigned), O-12 (scale hardware, deferred),
  O-17 (SKU format, deferred), O-18 (OTP, deferred), O-20 (reminder/statement
  scheduling collision). None block Phase 1.

### 2026-09-09 — Session 2 (continued): grill-with-docs, part 1

**Correction to an earlier claim in this file.** ADRs 0004 through 0009 were written
on 2026-09-08 but were dated 2026-09-06 in their headers, and several stated that a
client decision was "confirmed on 2026-09-06". I carried the date forward from
session 1 instead of checking it. All six headers and the affected in-text claims are
now corrected to 2026-09-08, and this note is left here rather than the edit being
made silently. ADRs 0001-0003 were genuinely written on 2026-09-06 and are unchanged.

**Decisions reached:** ADR-0004 quantity in thousandths, ADR-0005 weighed-item entry,
ADR-0006 document authority, ADR-0007 money rounding, ADR-0008 authentication and
access control, ADR-0009 multiple barcodes per product, ADR-0010 label production.
All Accepted. Resolved O-1, O-2, O-5, O-13, O-14. Raised O-11 through O-15.

### 2026-09-06 — Session 1: Kickoff and documentation system

**Done**
- Read the Development Specification, the Design System, and the standards
  reference in full before touching anything.
- Confirmed the project directory was empty; initialised a git repository on `main`
  with a `.gitignore` that excludes secrets, the SQLite database and its WAL/SHM
  sidecars, backups, and build output.
- Created the living documentation system: this file, `docs/adr/` with a template,
  and `docs/glossary.md` seeded with thirty domain terms.
- Copied the design assets into `docs/design/` per Design System 11: the clickable
  prototype and all nine reference screenshots.
- Drafted ADR-0001 (stack), ADR-0002 (data model), ADR-0003 (module boundaries), all
  as **Proposed**, to serve as concrete material for the grill session to attack.
- Verified the prototype against the Design System: eighteen colour tokens match the
  Appendix exactly, and the file makes zero external network requests, so the
  offline-asset rule holds.

**Found and reported**
- The `grill-with-docs` skill is not installed on this machine (B-1). Phase 0 cannot
  close without it.
- The development machine is Linux and the target is Windows (B-2). Phase 7 is
  unrunnable here.
- Ten unresolved design and data-model questions (O-1 … O-10), several of which are
  genuine contradictions between the two specification documents rather than mere
  gaps. O-1 (PIN vs password) and O-2 (fractional quantities) are the two that are
  expensive to get wrong, because both are frozen by the Phase 1 migration.
- Two minor prototype defects: a dead `fonts_embed.css` import, and woff rather than
  woff2 fonts.

**A correction to my own first assumption:** I initially expected the design assets
to be absent, since only PDFs were provided in conversation. They were present on
disk under `~/Downloads`. Recorded here rather than quietly fixed, per the
honest-reporting standard.

**Decision taken this session**
- On B-1, the human chose: install the skill and run it, rather than substituting an
  inline interview or waiving the gate. A scaffold was installed to
  `~/.claude/skills/grill-with-docs/SKILL.md` with the specification's exact
  frontmatter and a Claude-authored body, labelled as such in the file.

**Open / next**
- Human invokes `/grill-with-docs` against ADR-0002 and ADR-0003.
- The session must resolve O-1 and O-2 at minimum, since the Phase 1 migration
  freezes both.
- On completion, ADR-0001/0002/0003 move to Accepted and Phase 0's remaining steps
  (repo skeleton, config, logging, pytest scaffold) can begin.
- Nothing else should start before that.
