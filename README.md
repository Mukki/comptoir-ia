# Le Comptoir

A Django loyalty-card application for a small coffee shop (course 8INF228,
UQAC). This is assignment 1: customer registration, the 10-stamps-then-free
loyalty rule, prepaid cards, and the two counter screens. See
`docs/assignments/assignment1.md` for the requirements and `docs/adr/` for
the grey-zone decisions made along the way.

## Installation (on a clean machine)

Prerequisites: Python 3.13 and [uv](https://docs.astral.sh/uv/).

```bash
git clone <repo-url>
cd comptoir-ia
uv sync
cp .env.example .env
uv run python src/manage.py migrate
uv run python src/manage.py seed_demo_data
uv run python src/manage.py createsuperuser
uv run python src/manage.py runserver
```

- Counter screen 1 (find or create a customer): http://127.0.0.1:8000/
- Admin (list/create customers): http://127.0.0.1:8000/admin/, using the
  account created by `createsuperuser` above.

## Demo accounts

`seed_demo_data` creates three customers to click through:

| Name | Phone | State |
|---|---|---|
| Alex Tremblay | 4185551000 | 1 banked free coffee available |
| Sam Tremblay | 4185552000 | prepaid card, 10 of 11 credits left |
| Jo Bouchard | 4185553000 | 3 of 10 stamps |

## Tests

```bash
uv run pytest
```

## Quality checks

```bash
uv run ruff format .
uv run ruff check .
uv run python src/manage.py makemigrations --check --dry-run
```
