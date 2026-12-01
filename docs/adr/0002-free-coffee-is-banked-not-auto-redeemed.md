# 2. Free coffee is banked, not auto-redeemed

Date: 2026-11-30

## Status

Accepted

## Context

Assignment 1 asks whether, on the 11th visit, the free coffee is granted
automatically, or whether the customer accumulates a reward they can spend
later, "maybe not today, maybe on a more expensive drink."

## Decision

Reaching the 10th stamp-counted purchase grants an available `CreditEntry`
(origin `reward`) into the customer's ledger. It is **not** automatically
applied to any purchase. The customer spends it whenever they (via the
barista) choose, on any coffee. There is no cap on how many unredeemed
rewards a customer can hold at once.

## Consequences

- The counter screen that records a purchase must offer an explicit choice
  between "pay normally" and "redeem a credit" — it cannot silently
  auto-apply a reward just because one is available.
- A customer can bank multiple rewards simultaneously (e.g. from two
  separate runs of 10 purchases without redeeming either).
- This raises a follow-up question — whether banked rewards expire — which
  is settled separately (see ADR 0003).
