# 6. Load .env with python-dotenv

Date: 2026-11-30

## Status

Accepted

## Context

The project's own convention requires configuration to come from
environment variables, documented in `.env.example`, with no secret
committed to the repository. Plain `startproject` scaffolding (ADR 0005)
provides no mechanism to load a `.env` file into the process environment.

The two realistic options were: (a) document `uv run --env-file .env ...`
on every command, adding no dependency but easy to forget in daily use; or
(b) add a small dependency that loads `.env` automatically.

## Decision

Add `python-dotenv` as a runtime dependency. `config/settings.py` calls
`load_dotenv()` once, at import time, before reading any `os.environ`
value, so `.env` is picked up automatically for `manage.py`, `pytest`, and
any other entry point — no flag to remember.

## Consequences

- One new runtime dependency, explicitly approved rather than added
  silently, per the project's "no new dependency without asking" rule.
- Every command (`runserver`, `migrate`, `pytest`, management commands)
  behaves consistently without needing a repeated shell flag.
- `.env` itself stays untracked (`.gitignore`); only `.env.example`
  documents the variables.
