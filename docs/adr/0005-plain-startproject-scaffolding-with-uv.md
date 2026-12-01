# 5. Plain startproject scaffolding with uv

Date: 2026-11-30

## Status

Accepted

## Context

Assignment 1 recommends `cookiecutter-django` for its environment-split
settings, user management, and quality tooling, but explicitly allows plain
`django-admin startproject` as well, warning that cookiecutter-django
generates many files that won't be useful for several weeks.

## Decision

The project is scaffolded with plain `django-admin startproject` (project
`config`) and `manage.py startapp` (app `loyalty`), both under `src/`, as
shown in the assignment's own example repository layout. Dependencies are
managed with `uv` (`pyproject.toml` / `uv.lock`), targeting Python 3.13.

## Consequences

- The project structure is minimal and fully understood; nothing is
  present that isn't used yet.
- Environment-variable-driven configuration, linting (`ruff`), and test
  tooling (`pytest` / `pytest-django`) are set up by hand rather than
  inherited from a template (see ADR 0006 for `.env` loading specifically).
- If later assignments need things cookiecutter-django would have provided
  out of the box (e.g. split settings per environment, a custom user model),
  they will be added deliberately, when actually needed, as their own
  change — not pre-built now.
