# Design notes

## Domain model

- **Customer** — identified by a normalized (digits-only) phone number
  (unique); a `display_name` for the barista to confirm identity, not used
  for lookup.
- **PrepaidCardIssuance** — one row per card sold: which customer, when,
  how many credits (11 by default).
- **CreditEntry** — the unified ledger of consumable coffee credits. Each
  row is tagged by `origin` (`reward` or `card`) and, if `card`, linked to
  the `PrepaidCardIssuance` it came from. A credit is consumed exactly when
  a `Purchase` points at it through `consumed_credit` — there is no
  separate `status` column, so the database itself guarantees a credit can
  never be spent twice.
- **Purchase** — one row per coffee served. `consumed_credit` is null for a
  stamp-counted purchase (counts toward the next reward), or points at the
  specific credit it redeemed.

```
Customer 1---* Purchase
Customer 1---* CreditEntry
Customer 1---* PrepaidCardIssuance 1---* CreditEntry (origin=card)
CreditEntry 1---0..1 Purchase (via consumed_credit)
```

## Decisions

Every grey zone the assignment left open, and the practical choices that
followed from them, were decided with the project owner before being
built — see `docs/adr/` for the full record:

- [ADR 0001](adr/0001-single-ledger-with-provenance-for-stamps-and-prepaid-cards.md) — one ledger, tagged by origin, consumed FIFO.
- [ADR 0002](adr/0002-free-coffee-is-banked-not-auto-redeemed.md) — rewards are banked, not auto-applied.
- [ADR 0003](adr/0003-no-expiration-for-banked-credits.md) — no expiration, ever.
- [ADR 0004](adr/0004-customer-identification-by-normalized-phone-number.md) — phone number, normalized, plus a display name.
- [ADR 0005](adr/0005-plain-startproject-scaffolding-with-uv.md) — plain `startproject`, not cookiecutter-django.
- [ADR 0006](adr/0006-env-loading-with-python-dotenv.md) — `python-dotenv` loads `.env`.

## Known weaknesses

- **No authentication yet.** Anyone who can reach the server can use both
  counter screens and the admin. Expected to be addressed starting with
  assignment 2.
- **FIFO under concurrency.** `record_purchase_with_credit` and
  `register_stamp_purchase` use `select_for_update()` to serialize
  concurrent redemptions/stamp-counting for the same customer, but this has
  no effect on SQLite (which doesn't support row locking) and has not been
  load-tested under real concurrency.
- **Phone validation is shape-only.** `normalize_phone_number` strips
  non-digit characters; it does not validate that the result is a
  plausible phone number (length, area code, country code).
- **Full history, not bare counters.** `Purchase` and `CreditEntry` keep a
  row per event rather than a running counter per customer. This is more
  data to carry for assignment 1's own needs, but was chosen deliberately
  because assignment 2 is expected to need exactly this history — not
  treated as a v1 shortcut.
- **"Production ready" scope.** The project owner asked for the most
  production-ready implementation reasonably possible for this assignment.
  Read here as: rigorous domain model, service layer, and tests within
  assignment 1's actual scope — not as deployment infrastructure (Docker,
  CI, logging/monitoring), which the assignment explicitly does not ask
  for and which `CLAUDE.md`'s "nothing that was not asked for" rule rules
  out building ahead of need.
