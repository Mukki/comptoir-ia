# 1. Single ledger with provenance for stamps and prepaid cards

Date: 2026-11-30

## Status

Accepted

## Context

Assignment 1 defines two loyalty mechanisms — the 10-stamps-then-free-coffee
rule, and the prepaid card (11 coffees for the price of 10) — but deliberately
refuses to say whether they are "two ways to feed the same counter, or two
distinct concepts that coexist." It asks explicitly: if a customer has a
partially-used prepaid card and buys a coffee at the counter, does that count
toward their stamps?

## Decision

There is a single ledger of consumable "coffee credits" per customer
(`CreditEntry`), not two separate balances. Each credit entry is tagged with
its origin: `reward` (earned via 10 stamp-counted purchases) or `card`
(bought as part of a prepaid card). Credits are consumed FIFO (oldest first),
regardless of origin, when a customer redeems a free/prepaid coffee.

A purchase paid for by consuming a credit (reward or card) is a different
kind of event from a stamp-counted purchase, and never also counts as a
stamp. This directly answers the assignment's own question: a coffee paid
via a prepaid card does **not** advance the customer toward their next
reward.

## Consequences

- One consumption code path (FIFO over `CreditEntry`) serves both reward
  redemption and prepaid-card usage — no branching logic to keep two
  balances consistent.
- The owner's request to "distinguish the two in the numbers" is still
  answerable: statistics group `CreditEntry` by `origin`.
- The schema needs a way to record, per purchase, whether it was
  stamp-counted or credit-funded, and if credit-funded, which specific
  credit was consumed (see the `Purchase.consumed_credit` field).
