# Le Comptoir — instructions for the agent

A Django loyalty-card application for a coffee shop (course 8INF228, UQAC). The project grows assignment after assignment: the assignment statements are in `docs/assignments/` (`assignment1.md`, `assignment2.md`, `assignment3.md` — written in French). **The statement of the current assignment is the only source of requirements.**

## How we work

- **Requirements first, then the plan, code last.** For each assignment: list the requirements, the grey areas and your questions; wait for my decisions; propose a plan in small steps; wait for my approval.
- **Never settle a grey area yourself.** Present 2 or 3 options with what each one costs, then ask. My decisions go into an ADR (`docs/adr/`, Nygard template), never only into the code.
- **Nothing that was not asked for.** No payments (ever), no API, no extra Django app, no new dependency without asking me. If an idea seems useful, propose it and explain what it costs.
- **Small steps.** One step = one coherent change + its tests + one commit.
- **Prove it, don't claim it.** "It works" means: you ran the command and you show the output.

## Architecture

- A single Django app: `loyalty`. Views are thin; **business rules live in `loyalty/services.py`** (service layer). Templates contain none.
- Permissions are checked **server-side**, never only in what is displayed.
- Configuration comes **from environment variables** (`.env.example` documents each one). No secret in the repository, ever.

## Code and documentation

- Python 3.13, Django, dependencies managed with **uv** (`pyproject.toml`, `uv.lock`).
- **Everything in English**: code, identifiers, comments, commit messages, README, ADRs and all documentation. The user interface shown to the café staff is in French.
- Formatting and linting: `uv run ruff format .` then `uv run ruff check .`.

## Tests and definition of done

- Tests with **pytest** and pytest-django: `uv run pytest`. Every business rule and every settled grey area has its test.
- **Never change an existing test to make it pass** without telling me and explaining why the rule changed.
- A step is done when: `uv run pytest` passes, `uv run python src/manage.py makemigrations --check --dry-run` finds nothing, and ruff reports nothing.

## Database and migrations

- **Never modify or delete a migration that has already shipped** (present in a `v*` tag). To change the schema: a new migration. To transform data: a data migration.
- After every model change, check that a database from the previous version upgrades **without data loss** (the `balances` command, from assignment 2 on).

## Git and GitHub

- Short commits, imperative mood, in English.
- **Tags (`v1.0.0`…) and merges into the base branch are mine.** Work on a branch and open a pull request with `gh` when I ask.

## Documentation to keep up to date

- `README.md`: installation steps that work **to the letter** on a clean machine, demo accounts, the test command.
- `docs/conception.md`: domain model, decisions with links to the ADRs, and a "Known weaknesses" section.
- `AI-USAGE.md`: one section per assignment — what the AI produced, what I **rejected or corrected**, and why.
