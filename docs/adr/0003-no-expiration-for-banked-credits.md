# 3. No expiration for banked credits

Date: 2026-11-30

## Status

Accepted

## Context

Having decided that free coffees are banked rather than auto-redeemed (ADR
0002), the assignment's own follow-up question applies: "what happens if a
customer accumulates three unused rewards — does it expire?" Nothing in the
assignment statement specifies a duration, and inventing one would be an
arbitrary business rule nobody asked for.

## Decision

Neither reward credits nor prepaid-card credits ever expire. There is no
expiration date field on `CreditEntry` and no cleanup job.

## Consequences

- No logic to write or test for this assignment: a credit granted a year ago
  is exactly as redeemable as one granted a minute ago.
- A customer could in theory accumulate many unused credits over time; this
  is accepted as within scope for assignment 1 and not treated as a bug.
- If a future assignment introduces an expiration policy, it will require a
  new migration (e.g. adding a nullable `expires_at` column) rather than
  modifying this one — consistent with the project's rule to never rewrite
  a shipped migration.
