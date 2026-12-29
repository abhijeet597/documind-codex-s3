# DocuMind

## Layout
- app.py is the page. assistant.py writes answers. retriever.py searches docs/.
- orders.py is the only file that reads support.db.
- build_db.py creates support.db. Never edit the database by hand.

## Commands
- Run the tests: python -m pytest -q
- Rebuild the database: python build_db.py

## Rules
- All SQL uses ? parameters, never f-strings.
- Archived orders are never returned to the user.
- Every function has a docstring and a test.
- Do not add packages without asking.

## Before you finish
- Run the tests and show the full output.
- List the files you changed.
