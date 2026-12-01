# 4. Customer identification by normalized phone number

Date: 2026-11-30

## Status

Accepted

## Context

Assignment 1 explicitly leaves open how a customer is recognized at the
counter — phone number, email, name, a code on a physical card, or
something else — and warns that the choice affects speed at the counter,
duplicate records, and what happens when two customers share a common name.

## Decision

Customers are identified by phone number. The canonical stored value keeps
digits only; any input is normalized the same way before lookup or
creation, so differently-formatted input (e.g. `(418) 555-1000` and
`4185551000`) resolves to the same customer. Phone number is unique and
mandatory.

A `display_name` field is also added, even though the assignment does not
name it explicitly. Without it, a barista would have no quick way to
visually confirm "is this really the right customer?" beyond a bare phone
number, which undercuts the "find a customer in a few seconds" requirement.
`display_name` is not unique and is never used for lookup — it exists only
for display and confirmation at the counter.

## Consequences

- The "two customers named Tremblay" problem does not arise, because lookup
  never goes through the name — phone number is the only identifying key.
- A customer without a phone number cannot be registered. Accepted as a
  constraint for assignment 1.
- The transformation from raw input to the canonical normalized form is a
  business rule and lives in `loyalty/services.py`, not in the model or the
  template, per the project's architecture rule.
- "Fuzzy" here means format-insensitive equality, not partial or
  typo-tolerant search; nothing resembling autocomplete was requested.
