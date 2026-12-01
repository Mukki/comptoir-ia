# AI usage

This file tracks, per assignment, what the AI (Claude Code) produced and
what the project owner rejected or corrected, and why.

## Assignment 1

### What AI produced

The full assignment 1 implementation, under the project owner's direction:
the requirements/grey-zone analysis, the six ADRs in `docs/adr/` recording
decisions the project owner made (not the AI), the Django project scaffold,
the `loyalty` app (models, service layer, admin, the two mandatory counter
screens, a demo-data seed command), and this documentation set
(`README.md`, `docs/conception.md`, this file).

Every grey zone from the assignment statement, and every practical
implementation choice with a real trade-off (data model richness, `.env`
loading mechanism, where to put prepaid-card sale in the UI, documentation
filenames), was presented to the project owner as 2-4 options with their
costs, and decided by them before being built — never settled unilaterally
by the AI.

### What was rejected or corrected, and why

- An early commit message was written in French; `CLAUDE.md` requires
  English commit messages. Caught by the AI itself before any further
  commits; left as-is rather than amended, since amending a commit without
  being explicitly asked to is against this project's git safety rules.
  All commit messages from that point on are in English.
- (To be completed by the project owner as review happens.)
