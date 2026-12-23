# 建築工程實驗室管理系統

[English](README.md) | [简体中文](README.zh-CN.md) | 繁體中文 | [日本語](README.ja.md)

建築工程實驗室管理系統（`lab-management-system-fastapi`）——一句話系統定位（待補）。

本倉為《（書稿資訊待補）》案例（待補）的可執行配套工程，是書稿程式碼塊的 **source of truth**。

## 快速開始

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

按特性分點描述核心功能（見 `docs/functions/function-tree.md`）。

## 技術棧

| 技術 | 版本 |
| :--- | :--- |
| Python | 3.11（pyproject target） |
| FastAPI | ≥0.115 + uvicorn + SQLAlchemy 2 + psycopg2 |
| ruff / mypy | suite 釘版全域性工具鏈（gate.py RUFF_PINNED_VERSION，專案 venv 禁裝遮蔽版） |

> 依賴版本與 `version-lock.json` 的 `version_lock` 一致，不引入 lock 外的庫。

## 配套書籍及章節對映

| 章 | 主題 | 對應原始檔 |
| :--- | :--- | :--- |
| （待補） | | |

### 書一《FastAPI 从入门到项目实践》（卷一—卷二—卷三—卷四—卷五）

- 書稿定位：xr-know-026，第 2、3、4、5、6、8、9、16、20、22、23、25、26、27、28、31、32、33、34、36、37、38 章正文程式碼塊掛本倉 `source=` 錨點
- 配套版本：`v0.1.6-20261210`（registry 凍結 tag，程式碼以此為準）

| 章 | 章題 | 對應原始檔 |
| :--- | :--- | :--- |
| 2 | 型別註解與 Pydantic 資料建模 | `src/lab_management_system_fastapi/impl/inspection_catalog_impl.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api_base.py` + `src/lab_management_system_fastapi/models/catalog_list_models200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_specs200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_grades200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_brands200_response.py` + `src/lab_management_system_fastapi/models/create_catalog_entry_request.py` + `src/lab_management_system_fastapi/models/update_catalog_entry_request.py` |
| 3 | HTTP 協定與 RESTful API 設計 | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/samples_api_base.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/apis/test_records_api_base.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `src/lab_management_system_fastapi/models/sample.py` + `src/lab_management_system_fastapi/models/test_record.py` + `src/lab_management_system_fastapi/models/assign_task_request.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 4 | 非同步程式設計與 asyncio | `src/lab_management_system_fastapi/impl/summary_impl.py` + `src/lab_management_system_fastapi/apis/summary_api.py` + `src/lab_management_system_fastapi/apis/summary_api_base.py` + `src/lab_management_system_fastapi/models/summary_column.py` + `src/lab_management_system_fastapi/models/summary_data.py` + `tests/test_summary.py` |
| 5 | 相依性注入思想 | `src/lab_management_system_fastapi/impl/auth_impl.py` + `src/lab_management_system_fastapi/impl/security.py` + `src/lab_management_system_fastapi/impl/directory.py` + `src/lab_management_system_fastapi/impl/menu_cache.py` + `src/lab_management_system_fastapi/impl/saas_client.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` + `src/lab_management_system_fastapi/models/auth_context.py` + `src/lab_management_system_fastapi/models/menu_node.py` |
| 6 | 測試基座 pytest | `tests/conftest.py` + `tests/test_contracts_receipts.py` |
| 8 | 第一個 FastAPI 服務 | `src/lab_management_system_fastapi/app.py` |
| 9 | 路由與參數校驗 | `src/lab_management_system_fastapi/impl/inspection_catalog_impl.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api_base.py` + `src/lab_management_system_fastapi/models/catalog_list_models200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_specs200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_grades200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_brands200_response.py` + `src/lab_management_system_fastapi/models/create_catalog_entry_request.py` + `src/lab_management_system_fastapi/models/update_catalog_entry_request.py` |
| 16 | SQLAlchemy 2.0 資料建模 | `src/lab_management_system_fastapi/entities.py` + `src/lab_management_system_fastapi/impl/contracts_impl.py` + `src/lab_management_system_fastapi/models/contract.py` |
| 20 | 快取層設計 | `src/lab_management_system_fastapi/impl/directory.py` + `src/lab_management_system_fastapi/impl/menu_cache.py` + `src/lab_management_system_fastapi/impl/security.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` |
| 22 | 資料層測試策略 | `tests/conftest.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 23 | 設定管理與十二要素 | `deploy/lab-management-system-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 25 | 契約治理與 OpenAPI 治理 | `openapitools.json` |
| 26 | 容器化 Docker | `Dockerfile` + `pyproject.toml` |
| 27 | CI/CD 管線 | `pyproject.toml` + `.github/workflows/ci.yml` |
| 28 | 部署拓撲與行程模型 | `deploy/lab-management-system-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 31 | SSO 單一登入（雙專案整合） | `src/lab_management_system_fastapi/impl/saas_client.py` + `src/lab_management_system_fastapi/impl/auth_impl.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` |
| 32 | OAuth2 用戶端與權杖治理 | `src/lab_management_system_fastapi/impl/saas_client.py` |
| 33 | WebSocket 即時通訊 | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/models/receipt_result.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `tests/test_contracts_receipts.py` |
| 34 | 背景工作與訊息佇列深化 | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `tests/test_contracts_receipts.py` |
| 36 | 全文搜尋 | `src/lab_management_system_fastapi/impl/contracts_impl.py` + `src/lab_management_system_fastapi/apis/contracts_api.py` + `src/lab_management_system_fastapi/apis/contracts_api_base.py` + `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/entities.py` + `tests/test_contracts_receipts.py` |
| 37 | 高可用與故障演練 | `deploy/lab-management-system-fastapi.sh` |
| 38 | 收官覆盤與能力地圖 | `README.md` + `PLAN.md` |

### 書二《MCP 从入门到项目实践》（卷一—卷二—卷三—卷五）

- 書稿定位：xr-know-027，第 1、2、3、4、5、6、7、8、9、10、11、12、13、14、15、16、17、18、19、20、21、22、23、31、33、34 章正文程式碼塊掛本倉 `source=` 錨點
- 配套版本：`v0.1.6-20261210`（registry 凍結 tag，程式碼以此為準）

| 章 | 章題 | 對應原始檔 |
| :--- | :--- | :--- |
| 1 | 為什麼需要 MCP：Agent 與工具的 M×N 難題 | — |
| 2 | MCP 架構總覽：Host/Client/Server 三角色 | — |
| 3 | 協定三大原語：tools/resources/prompts | — |
| 4 | 第一個 MCP Server：FastMCP 起步 | — |
| 5 | 接入真實用戶端 | — |
| 6 | stdio 傳輸深入與除錯方法 | — |
| 7 | 卷一收官：從 hello-world 到工程化的問題清單 | — |
| 8 | JSON-RPC 與協定訊息層 | — |
| 9 | Streamable HTTP 與 SSE 傳輸 | — |
| 10 | 會話與生命週期管理 | — |
| 11 | 能力協商與協定版本 | — |
| 12 | tools 進階：schema 設計與錯誤回傳 | — |
| 13 | resources 與 prompts 進階 | — |
| 14 | 驗證與安全：OAuth 與最小權限 | — |
| 15 | 專案導覽：認識實驗室管理系統 | `src/lab_management_system_fastapi/app.py` + `src/lab_management_system_fastapi/entities.py` + `tests/conftest.py` |
| 16 | 設計接入面：哪些業務值得 MCP 化 | `src/lab_management_system_fastapi/apis/contracts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/samples_api.py` |
| 17 | 第一批工具：樣品查詢 | `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/models/sample.py` |
| 18 | 檢測記錄流轉工具：寫入類工具的事務與冪等 | `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/models/test_records_set_verdict_request.py` |
| 19 | resources：統計報表 | `src/lab_management_system_fastapi/impl/summary_impl.py` + `src/lab_management_system_fastapi/apis/summary_api.py` + `src/lab_management_system_fastapi/models/summary_data.py` |
| 20 | 錯誤處理與可觀測性 | `src/lab_management_system_fastapi/impl/errors.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` |
| 21 | 測試 MCP Server | `tests/conftest.py` + `tests/test_flow_test_records.py` |
| 22 | prompts：領域提示範本 | `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` |
| 23 | 專案一收官：一條檢測鏈路的全景覆盤 | — |
| 31 | 效能與並行 | — |
| 33 | CI 與程式碼品質 | — |
| 34 | 從 REST 到 MCP 的遷移方法論 | `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/summary_api.py` |

### 書三《RAG 从入门到项目实践》（卷三—卷五）

- 書稿定位：xr-know-028，第 14、15、26 章正文程式碼塊掛本倉 `source=` 錨點
- 配套版本：`v0.1.6-20261210`（registry 凍結 tag，程式碼以此為準）

| 章 | 章題 | 對應原始檔 |
| :--- | :--- | :--- |
| 14 | lab 案例一：實驗室管理系統的規程問答 | — |
| 15 | lab 案例二：結構化與非結構化混合檢索 | `src/lab_management_system_fastapi/impl/config.py` + `src/lab_management_system_fastapi/impl/context.py` + `src/lab_management_system_fastapi/impl/errors.py` + `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/samples_api_base.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/apis/test_records_api_base.py` + `src/lab_management_system_fastapi/models/create_sample_receipt_request.py` + `src/lab_management_system_fastapi/models/create_sample_request.py` + `src/lab_management_system_fastapi/models/create_test_record_request.py` + `src/lab_management_system_fastapi/models/receipt_result.py` + `src/lab_management_system_fastapi/models/receipts_list_receipts200_response.py` + `src/lab_management_system_fastapi/models/sample.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `src/lab_management_system_fastapi/models/samples_list_samples200_response.py` + `src/lab_management_system_fastapi/models/test_record.py` + `src/lab_management_system_fastapi/models/test_records_list_test_records200_response.py` + `src/lab_management_system_fastapi/models/test_records_set_verdict_request.py` + `src/lab_management_system_fastapi/models/update_sample_ext_request.py` + `src/lab_management_system_fastapi/models/update_sample_receipt_request.py` + `src/lab_management_system_fastapi/models/update_sample_request.py` + `src/lab_management_system_fastapi/models/update_test_record_request.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 26 | 評測回歸門禁：讓每次改動都可對照 | — |
## 快速連結

- [CLAUDE.md](CLAUDE.md) — 開發約定與編碼規範
- [系統架構.md](docs/ARCHITECTURE.md) — 結構 / 邊界 / 資料流 / 決策
- [功能規格.md](docs/functions/function-tree.md) — 功能名稱、描述與驗收標準
- [未來開發計劃](PLAN.md) — 待辦與迭代方向
- [更新日誌](CHANGELOG.md) — 版本變更記錄
