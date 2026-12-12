# Construction Engineering Laboratory Management System

English | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

Construction Engineering Laboratory Management System (`lab-management-system-fastapi`) — one-line system positioning (TBD).

This repository is the runnable companion project of the case (TBD) in "(book info TBD)", and serves as the **source of truth** for the book's code blocks.

## Quick Start

```bash
# Prerequisite: Python 3.11+, with the in-repo .venv ready (L4 uses .venv\Scripts\python.exe)
.venv/Scripts/pip install -e ".[dev]"                # Install dependencies (pyproject main deps + dev group)
ruff format --check src tests                        # L1 formatting
ruff check src tests                                 # L2 static checks
mypy --strict src                                    # L3 typing (strict)
.venv/Scripts/python.exe -m pytest -q --tb=short     # L4 tests
PYTHONPATH=src uvicorn lab_management_system_fastapi.app:app --port 5207   # Run the service locally (entry: src/lab_management_system_fastapi/app.py)
```

## Features

Core functionality described feature by feature (see `docs/functions/function-tree.md`).

## Tech Stack

| Technology | Version |
| :--- | :--- |
| Python | 3.11 (pyproject target) |
| FastAPI | ≥0.115 + uvicorn + SQLAlchemy 2 + psycopg2 |
| ruff / mypy | suite pinned global toolchain (gate.py RUFF_PINNED_VERSION; shadowing versions are forbidden in the project venv) |

> Dependency versions match the `version_lock` in `version-lock.json`; do not introduce libraries outside the lock.

## Companion Books and Chapter Mapping

| Chapter | Topic | Source Files |
| :--- | :--- | :--- |
| (TBD) | | |

## Quick Links

- [CLAUDE.md](CLAUDE.md) — development conventions and coding standards
- [System Architecture](docs/ARCHITECTURE.md) — structure / boundaries / data flow / decisions
- [Function Spec](docs/functions/function-tree.md) — function names, descriptions, and acceptance criteria
- [Future Development Plan](PLAN.md) — to-dos and iteration direction
- [Changelog](CHANGELOG.md) — version change history
