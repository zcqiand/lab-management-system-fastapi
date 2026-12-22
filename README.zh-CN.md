# 建筑工程实验室管理系统

[English](README.md) | 简体中文 | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

建筑工程实验室管理系统（`lab-management-system-fastapi`）——一句话系统定位（待补）。

本仓为《（书稿信息待补）》案例（待补）的可运行配套工程，是书稿代码块的 **source of truth**。

## 快速开始

```bash
# 前置：python 3.11+，仓内 .venv 就绪（L4 用 .venv\Scripts\python.exe）
.venv/Scripts/pip install -e ".[dev]"                # 安装依赖（pyproject 主依赖 + dev 组）
ruff format --check src tests                        # L1 格式
ruff check src tests                                 # L2 静态
mypy --strict src                                    # L3 类型（strict）
.venv/Scripts/python.exe -m pytest -q --tb=short     # L4 测试
PYTHONPATH=src uvicorn lab_management_system_fastapi.app:app --port 5207   # 本地起服务（入口 src/lab_management_system_fastapi/app.py）
```

## 功能特性

按特性分点描述核心功能（见 `docs/functions/function-tree.md`）。

## 技术栈

| 技术 | 版本 |
| :--- | :--- |
| Python | 3.11（pyproject target） |
| FastAPI | ≥0.115 + uvicorn + SQLAlchemy 2 + psycopg2 |
| ruff / mypy | suite 钉版全局工具链（gate.py RUFF_PINNED_VERSION，项目 venv 禁装遮蔽版） |

> 依赖版本与 `version-lock.json` 的 `version_lock` 一致，不引入 lock 外的库。

## 配套书籍及章节映射

| 章 | 主题 | 对应源文件 |
| :--- | :--- | :--- |
| （待补） | | |

### 书一《FastAPI 从入门到项目实践》（卷一—卷二—卷三—卷四—卷五）

- 书稿定位：xr-know-026，第 2、3、4、5、6、8、9、16、20、22、23、25、26、27、28、31、32、33、34、36、37、38 章正文代码块挂本仓 `source=` 锚点
- 配套版本：`v0.1.6-20261210`（registry 冻结 tag，代码以此为准）

| 章 | 章题 | 对应源文件 |
| :--- | :--- | :--- |
| 2 | 类型注解与 Pydantic 数据建模 | `src/lab_management_system_fastapi/impl/inspection_catalog_impl.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api_base.py` + `src/lab_management_system_fastapi/models/catalog_list_models200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_specs200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_grades200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_brands200_response.py` + `src/lab_management_system_fastapi/models/create_catalog_entry_request.py` + `src/lab_management_system_fastapi/models/update_catalog_entry_request.py` |
| 3 | HTTP 协议与 RESTful API 设计 | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/samples_api_base.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/apis/test_records_api_base.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `src/lab_management_system_fastapi/models/sample.py` + `src/lab_management_system_fastapi/models/test_record.py` + `src/lab_management_system_fastapi/models/assign_task_request.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 4 | 异步编程与 asyncio | `src/lab_management_system_fastapi/impl/summary_impl.py` + `src/lab_management_system_fastapi/apis/summary_api.py` + `src/lab_management_system_fastapi/apis/summary_api_base.py` + `src/lab_management_system_fastapi/models/summary_column.py` + `src/lab_management_system_fastapi/models/summary_data.py` + `tests/test_summary.py` |
| 5 | 依赖注入思想 | `src/lab_management_system_fastapi/impl/auth_impl.py` + `src/lab_management_system_fastapi/impl/security.py` + `src/lab_management_system_fastapi/impl/directory.py` + `src/lab_management_system_fastapi/impl/menu_cache.py` + `src/lab_management_system_fastapi/impl/saas_client.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` + `src/lab_management_system_fastapi/models/auth_context.py` + `src/lab_management_system_fastapi/models/menu_node.py` |
| 6 | 测试基座 pytest | `tests/conftest.py` + `tests/test_contracts_receipts.py` |
| 8 | 第一个 FastAPI 服务 | `src/lab_management_system_fastapi/app.py` |
| 9 | 路由与参数校验 | `src/lab_management_system_fastapi/impl/inspection_catalog_impl.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api_base.py` + `src/lab_management_system_fastapi/models/catalog_list_models200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_specs200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_grades200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_brands200_response.py` + `src/lab_management_system_fastapi/models/create_catalog_entry_request.py` + `src/lab_management_system_fastapi/models/update_catalog_entry_request.py` |
| 16 | SQLAlchemy 2.0 数据建模 | `src/lab_management_system_fastapi/entities.py` + `src/lab_management_system_fastapi/impl/contracts_impl.py` + `src/lab_management_system_fastapi/models/contract.py` |
| 20 | 缓存层设计 | `src/lab_management_system_fastapi/impl/directory.py` + `src/lab_management_system_fastapi/impl/menu_cache.py` + `src/lab_management_system_fastapi/impl/security.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` |
| 22 | 数据层测试策略 | `tests/conftest.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 23 | 配置管理与十二要素 | `deploy/lab-management-system-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 25 | 契约治理与 OpenAPI 治理 | `openapitools.json` |
| 26 | 容器化 Docker | `Dockerfile` + `pyproject.toml` |
| 27 | CI/CD 流水线 | `pyproject.toml` + `.github/workflows/ci.yml` |
| 28 | 部署拓扑与进程模型 | `deploy/lab-management-system-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 31 | SSO 单点登录（双项目集成） | `src/lab_management_system_fastapi/impl/saas_client.py` + `src/lab_management_system_fastapi/impl/auth_impl.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` |
| 32 | OAuth2 客户端与令牌治理 | `src/lab_management_system_fastapi/impl/saas_client.py` |
| 33 | WebSocket 实时通信 | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/models/receipt_result.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `tests/test_contracts_receipts.py` |
| 34 | 后台任务与消息队列深化 | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `tests/test_contracts_receipts.py` |
| 36 | 全文搜索 | `src/lab_management_system_fastapi/impl/contracts_impl.py` + `src/lab_management_system_fastapi/apis/contracts_api.py` + `src/lab_management_system_fastapi/apis/contracts_api_base.py` + `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/entities.py` + `tests/test_contracts_receipts.py` |
| 37 | 高可用与故障演练 | `deploy/lab-management-system-fastapi.sh` |
| 38 | 收官复盘与能力地图 | `README.md` + `PLAN.md` |

### 书二《MCP 从入门到项目实践》（卷一—卷二—卷三—卷五）

- 书稿定位：xr-know-027，第 1、2、3、4、5、6、7、8、9、10、11、12、13、14、15、16、17、18、19、20、21、22、23、31、33、34 章正文代码块挂本仓 `source=` 锚点
- 配套版本：`v0.1.6-20261210`（registry 冻结 tag，代码以此为准）

| 章 | 章题 | 对应源文件 |
| :--- | :--- | :--- |
| 1 | 为什么需要 MCP：Agent 与工具的 M×N 难题 | — |
| 2 | MCP 架构总览：Host/Client/Server 三角色 | — |
| 3 | 协议三大原语：tools/resources/prompts | — |
| 4 | 第一个 MCP Server：FastMCP 起步 | — |
| 5 | 接入真实客户端 | — |
| 6 | stdio 传输深入与调试方法 | — |
| 7 | 卷一收官：从 hello-world 到工程化的问题清单 | — |
| 8 | JSON-RPC 与协议消息层 | — |
| 9 | Streamable HTTP 与 SSE 传输 | — |
| 10 | 会话与生命周期管理 | — |
| 11 | 能力协商与协议版本 | — |
| 12 | tools 进阶：schema 设计与错误返回 | — |
| 13 | resources 与 prompts 进阶 | — |
| 14 | 鉴权与安全：OAuth 与最小权限 | — |
| 15 | 项目导览：认识实验室管理系统 | `src/lab_management_system_fastapi/app.py` + `src/lab_management_system_fastapi/entities.py` + `tests/conftest.py` |
| 16 | 设计接入面：哪些业务值得 MCP 化 | `src/lab_management_system_fastapi/apis/contracts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/samples_api.py` |
| 17 | 第一批工具：样品查询 | `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/models/sample.py` |
| 18 | 检测记录流转工具：写入类工具的事务与幂等 | `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/models/test_records_set_verdict_request.py` |
| 19 | resources：统计报表 | `src/lab_management_system_fastapi/impl/summary_impl.py` + `src/lab_management_system_fastapi/apis/summary_api.py` + `src/lab_management_system_fastapi/models/summary_data.py` |
| 20 | 错误处理与可观测性 | `src/lab_management_system_fastapi/impl/errors.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` |
| 21 | 测试 MCP Server | `tests/conftest.py` + `tests/test_flow_test_records.py` |
| 22 | prompts：领域提示模板 | `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` |
| 23 | 项目一收官：一条检测链路的全景复盘 | — |
| 31 | 性能与并发 | — |
| 33 | CI 与代码质量 | — |
| 34 | 从 REST 到 MCP 的迁移方法论 | `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/summary_api.py` |

### 书三《RAG 从入门到项目实践》（卷三—卷五）

- 书稿定位：xr-know-028，第 14、15、26 章正文代码块挂本仓 `source=` 锚点
- 配套版本：`v0.1.6-20261210`（registry 冻结 tag，代码以此为准）

| 章 | 章题 | 对应源文件 |
| :--- | :--- | :--- |
| 14 | lab 案例一：实验室管理系统的规程问答 | — |
| 15 | lab 案例二：结构化与非结构化混合检索 | `src/lab_management_system_fastapi/impl/config.py` + `src/lab_management_system_fastapi/impl/context.py` + `src/lab_management_system_fastapi/impl/errors.py` + `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/samples_api_base.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/apis/test_records_api_base.py` + `src/lab_management_system_fastapi/models/create_sample_receipt_request.py` + `src/lab_management_system_fastapi/models/create_sample_request.py` + `src/lab_management_system_fastapi/models/create_test_record_request.py` + `src/lab_management_system_fastapi/models/receipt_result.py` + `src/lab_management_system_fastapi/models/receipts_list_receipts200_response.py` + `src/lab_management_system_fastapi/models/sample.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `src/lab_management_system_fastapi/models/samples_list_samples200_response.py` + `src/lab_management_system_fastapi/models/test_record.py` + `src/lab_management_system_fastapi/models/test_records_list_test_records200_response.py` + `src/lab_management_system_fastapi/models/test_records_set_verdict_request.py` + `src/lab_management_system_fastapi/models/update_sample_ext_request.py` + `src/lab_management_system_fastapi/models/update_sample_receipt_request.py` + `src/lab_management_system_fastapi/models/update_sample_request.py` + `src/lab_management_system_fastapi/models/update_test_record_request.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 26 | 评测回归门禁：让每次改动都可对照 | — |
## 快速链接

- [CLAUDE.md](CLAUDE.md) — 开发约定与编码规范
- [系统架构.md](docs/ARCHITECTURE.md) — 结构 / 边界 / 数据流 / 决策
- [功能规格.md](docs/functions/function-tree.md) — 功能名称、描述与验收标准
- [未来开发计划](PLAN.md) — 待办与迭代方向
- [更新日志](CHANGELOG.md) — 版本变更记录
