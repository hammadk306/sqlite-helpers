# sqlite-helpers

Transactional SQLite key-value storage.

## Scope

Context-managed connections, parameterized statements, atomic batch upserts and explicit rollback behavior.

## Layout

```text
.github/workflows/ci.yml
pyproject.toml
src/sqlite_helpers/__init__.py
src/sqlite_helpers/__main__.py
src/sqlite_helpers/core.py
tests/test_core.py
```

## Run locally

Requires Python 3.11+. Create a virtual environment, activate it, then run:

```sh
python -m pip install -e ".[test]"
python -m sqlite_helpers
python -m pytest -q
```

## Verification and limitations

Local implementation; no external services are required for the included tests.

Verification command:

```sh
python -m pytest -q
```

**Local verification:** 2 local pytest tests passed. See the limitations above for checks that require another runtime or service.

Project status: local portfolio project / reference implementation.
