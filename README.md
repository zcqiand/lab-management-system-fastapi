# Construction Engineering Laboratory Management System

English | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

Construction Engineering Laboratory Management System (`lab-management-system-fastapi`) — a FastAPI-based management system for construction engineering laboratories, covering the full testing workflow from sample receipt and the inspection catalog to test records, verdicts, and statistical reporting.

This repository is the runnable companion project for the case in *《FastAPI 从入门到项目实践》 (FastAPI: From Basics to Practice)*, *《MCP 从入门到项目实践》 (MCP: From Basics to Practice)*, and *《RAG 从入门到项目实践》 (RAG: From Basics to Practice)*, and serves as the **source of truth** for the books' code blocks.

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
| Book 1 | *《FastAPI 从入门到项目实践》 (FastAPI: From Basics to Practice)* (Vol. I—II—III—IV—V) | see the Book 1 mapping table below |
| Book 2 | *《MCP 从入门到项目实践》 (MCP: From Basics to Practice)* (Vol. I—II—III—V) | see the Book 2 mapping table below |
| Book 3 | *《RAG 从入门到项目实践》 (RAG: From Basics to Practice)* (Vol. III—V) | see the Book 3 mapping table below |

### Book 1: *《FastAPI 从入门到项目实践》 (FastAPI: From Basics to Practice)* (Vol. I—II—III—IV—V)

- Book project: xr-know-026; code blocks in chapters 2, 3, 4, 5, 6, 8, 9, 16, 20, 22, 23, 25, 26, 27, 28, 31, 32, 33, 34, 36, 37, 38 anchor to this repo via `source=` tags
- Companion version: `v0.1.6-20261210` (registry frozen tag; the code follows this tag)

| Chapter | Chapter Title | Source Files |
| :--- | :--- | :--- |
| 2 | Type Annotations and Pydantic Data Modeling | `src/lab_management_system_fastapi/impl/inspection_catalog_impl.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api_base.py` + `src/lab_management_system_fastapi/models/catalog_list_models200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_specs200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_grades200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_brands200_response.py` + `src/lab_management_system_fastapi/models/create_catalog_entry_request.py` + `src/lab_management_system_fastapi/models/update_catalog_entry_request.py` |
| 3 | HTTP Protocol and RESTful API Design | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/samples_api_base.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/apis/test_records_api_base.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `src/lab_management_system_fastapi/models/sample.py` + `src/lab_management_system_fastapi/models/test_record.py` + `src/lab_management_system_fastapi/models/assign_task_request.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 4 | Asynchronous Programming and asyncio | `src/lab_management_system_fastapi/impl/summary_impl.py` + `src/lab_management_system_fastapi/apis/summary_api.py` + `src/lab_management_system_fastapi/apis/summary_api_base.py` + `src/lab_management_system_fastapi/models/summary_column.py` + `src/lab_management_system_fastapi/models/summary_data.py` + `tests/test_summary.py` |
| 5 | The Dependency Injection Paradigm | `src/lab_management_system_fastapi/impl/auth_impl.py` + `src/lab_management_system_fastapi/impl/security.py` + `src/lab_management_system_fastapi/impl/directory.py` + `src/lab_management_system_fastapi/impl/menu_cache.py` + `src/lab_management_system_fastapi/impl/saas_client.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` + `src/lab_management_system_fastapi/models/auth_context.py` + `src/lab_management_system_fastapi/models/menu_node.py` |
| 6 | Testing Foundation: pytest | `tests/conftest.py` + `tests/test_contracts_receipts.py` |
| 8 | Your First FastAPI Service | `src/lab_management_system_fastapi/app.py` |
| 9 | Routing and Parameter Validation | `src/lab_management_system_fastapi/impl/inspection_catalog_impl.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api_base.py` + `src/lab_management_system_fastapi/models/catalog_list_models200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_specs200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_grades200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_brands200_response.py` + `src/lab_management_system_fastapi/models/create_catalog_entry_request.py` + `src/lab_management_system_fastapi/models/update_catalog_entry_request.py` |
| 16 | Data Modeling with SQLAlchemy 2.0 | `src/lab_management_system_fastapi/entities.py` + `src/lab_management_system_fastapi/impl/contracts_impl.py` + `src/lab_management_system_fastapi/models/contract.py` |
| 20 | Cache Layer Design | `src/lab_management_system_fastapi/impl/directory.py` + `src/lab_management_system_fastapi/impl/menu_cache.py` + `src/lab_management_system_fastapi/impl/security.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` |
| 22 | Data Layer Testing Strategy | `tests/conftest.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 23 | Configuration Management and the Twelve-Factor Methodology | `deploy/lab-management-system-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 25 | Contract Governance and OpenAPI Governance | `openapitools.json` |
| 26 | Containerization with Docker | `Dockerfile` + `pyproject.toml` |
| 27 | CI/CD Pipeline | `pyproject.toml` + `.github/workflows/ci.yml` |
| 28 | Deployment Topology and Process Model | `deploy/lab-management-system-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 31 | SSO Single Sign-On (Dual-Project Integration) | `src/lab_management_system_fastapi/impl/saas_client.py` + `src/lab_management_system_fastapi/impl/auth_impl.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` |
| 32 | OAuth2 Client and Token Governance | `src/lab_management_system_fastapi/impl/saas_client.py` |
| 33 | Real-Time Communication with WebSocket | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/models/receipt_result.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `tests/test_contracts_receipts.py` |
| 34 | Background Tasks and Message Queues in Depth | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `tests/test_contracts_receipts.py` |
| 36 | Full-Text Search | `src/lab_management_system_fastapi/impl/contracts_impl.py` + `src/lab_management_system_fastapi/apis/contracts_api.py` + `src/lab_management_system_fastapi/apis/contracts_api_base.py` + `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/entities.py` + `tests/test_contracts_receipts.py` |
| 37 | High Availability and Failure Drills | `deploy/lab-management-system-fastapi.sh` |
| 38 | Wrap-Up Review and Capability Map | `README.md` + `PLAN.md` |

### Book 2: *《MCP 从入门到项目实践》 (MCP: From Basics to Practice)* (Vol. I—II—III—V)

- Book project: xr-know-027; code blocks in chapters 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 31, 33, 34 anchor to this repo via `source=` tags
- Companion version: `v0.1.6-20261210` (registry frozen tag; the code follows this tag)

| Chapter | Chapter Title | Source Files |
| :--- | :--- | :--- |
| 1 | Why MCP: The M×N Problem Between Agents and Tools | — |
| 2 | MCP Architecture Overview: The Host/Client/Server Trio | — |
| 3 | The Three Protocol Primitives: tools/resources/prompts | — |
| 4 | Your First MCP Server: Getting Started with FastMCP | — |
| 5 | Connecting Real Clients | — |
| 6 | stdio Transport in Depth and Debugging Techniques | — |
| 7 | Volume I Wrap-Up: From hello-world to Engineering, an Open Questions List | — |
| 8 | JSON-RPC and the Protocol Message Layer | — |
| 9 | Streamable HTTP and SSE Transport | — |
| 10 | Session and Lifecycle Management | — |
| 11 | Capability Negotiation and Protocol Versions | — |
| 12 | tools in Depth: Schema Design and Error Returns | — |
| 13 | resources and prompts in Depth | — |
| 14 | Authentication and Security: OAuth and Least Privilege | — |
| 15 | Project Tour: Meet the Laboratory Management System | `src/lab_management_system_fastapi/app.py` + `src/lab_management_system_fastapi/entities.py` + `tests/conftest.py` |
| 16 | Designing the Integration Surface: Which Business Functions Are Worth MCP-ifying | `src/lab_management_system_fastapi/apis/contracts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/samples_api.py` |
| 17 | The First Tools: Sample Queries | `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/models/sample.py` |
| 18 | Test-Record Workflow Tools: Transactions and Idempotency for Write-Type Tools | `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/models/test_records_set_verdict_request.py` |
| 19 | resources: Statistical Reports | `src/lab_management_system_fastapi/impl/summary_impl.py` + `src/lab_management_system_fastapi/apis/summary_api.py` + `src/lab_management_system_fastapi/models/summary_data.py` |
| 20 | Error Handling and Observability | `src/lab_management_system_fastapi/impl/errors.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` |
| 21 | Testing the MCP Server | `tests/conftest.py` + `tests/test_flow_test_records.py` |
| 22 | prompts: Domain Prompt Templates | `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` |
| 23 | Project 1 Wrap-Up: A Panoramic Review of One Testing Workflow | — |
| 31 | Performance and Concurrency | — |
| 33 | CI and Code Quality | — |
| 34 | Migration Methodology: From REST to MCP | `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/summary_api.py` |

### Book 3: *《RAG 从入门到项目实践》 (RAG: From Basics to Practice)* (Vol. III—V)

- Book project: xr-know-028; code blocks in chapters 14, 15, 26 anchor to this repo via `source=` tags
- Companion version: `v0.1.6-20261210` (registry frozen tag; the code follows this tag)

| Chapter | Chapter Title | Source Files |
| :--- | :--- | :--- |
| 14 | Lab Case 1: Procedure Q&A for the Laboratory Management System | — |
| 15 | Lab Case 2: Hybrid Retrieval over Structured and Unstructured Data | `src/lab_management_system_fastapi/impl/config.py` + `src/lab_management_system_fastapi/impl/context.py` + `src/lab_management_system_fastapi/impl/errors.py` + `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/samples_api_base.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/apis/test_records_api_base.py` + `src/lab_management_system_fastapi/models/create_sample_receipt_request.py` + `src/lab_management_system_fastapi/models/create_sample_request.py` + `src/lab_management_system_fastapi/models/create_test_record_request.py` + `src/lab_management_system_fastapi/models/receipt_result.py` + `src/lab_management_system_fastapi/models/receipts_list_receipts200_response.py` + `src/lab_management_system_fastapi/models/sample.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `src/lab_management_system_fastapi/models/samples_list_samples200_response.py` + `src/lab_management_system_fastapi/models/test_record.py` + `src/lab_management_system_fastapi/models/test_records_list_test_records200_response.py` + `src/lab_management_system_fastapi/models/test_records_set_verdict_request.py` + `src/lab_management_system_fastapi/models/update_sample_ext_request.py` + `src/lab_management_system_fastapi/models/update_sample_receipt_request.py` + `src/lab_management_system_fastapi/models/update_sample_request.py` + `src/lab_management_system_fastapi/models/update_test_record_request.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 26 | Evaluation Regression Gates: Making Every Change Comparable | — |

## Quick Links

- [CLAUDE.md](CLAUDE.md) — development conventions and coding standards
- [System Architecture](docs/ARCHITECTURE.md) — structure / boundaries / data flow / decisions
- [Function Spec](docs/functions/function-tree.md) — function names, descriptions, and acceptance criteria
- [Future Development Plan](PLAN.md) — to-dos and iteration direction
- [Changelog](CHANGELOG.md) — version change history
