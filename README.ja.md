# 建築工事ラボ管理システム

[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | 日本語

建築工事ラボ管理システム（`lab-management-system-fastapi`）——システム位置づけの一文（未定）。

本リポジトリは『（書籍情報未定）』のケース（未定）の実行可能な付属プロジェクトであり、書籍コードブロックの **source of truth** です。

## クイックスタート

```bash
# 前提: Python 3.11+、リポジトリ内の .venv が準備済み（L4 は .venv\Scripts\python.exe を使用）
.venv/Scripts/pip install -e ".[dev]"                # 依存関係のインストール（pyproject 本体依存 + dev グループ）
ruff format --check src tests                        # L1 フォーマット
ruff check src tests                                 # L2 静的解析
mypy --strict src                                    # L3 型検査（strict）
.venv/Scripts/python.exe -m pytest -q --tb=short     # L4 テスト
PYTHONPATH=src uvicorn lab_management_system_fastapi.app:app --port 5207   # ローカル起動（エントリ: src/lab_management_system_fastapi/app.py）
```

## 機能特性

主要機能を機能ごとに列挙して説明します（`docs/functions/function-tree.md` を参照）。

## 技術スタック

| 技術 | バージョン |
| :--- | :--- |
| Python | 3.11（pyproject ターゲット） |
| FastAPI | ≥0.115 + uvicorn + SQLAlchemy 2 + psycopg2 |
| ruff / mypy | suite 固定版グローバルツールチェーン（gate.py RUFF_PINNED_VERSION、プロジェクト venv への遮蔽版インストール禁止） |

> 依存バージョンは `version-lock.json` の `version_lock` と一致させており、lock 外のライブラリは導入しません。

## 関連書籍および章マッピング

| 章 | テーマ | 対応ソースファイル |
| :--- | :--- | :--- |
| （未定） | | |

### 書1《FastAPI 从入门到项目实践》（FastAPI 入門から実践へ）（第1巻—第2巻—第3巻—第4巻—第5巻）

- 書籍位置づけ：xr-know-026、第 2、3、4、5、6、8、9、16、20、22、23、25、26、27、28、31、32、33、34、36、37、38 章の本文コードブロックが本リポジトリの `source=` アンカーに紐付け
- 関連バージョン：`v0.1.6-20261210`（registry 凍結タグ、コードはこれを基準とする）

| 章 | 章題 | 対応ソースファイル |
| :--- | :--- | :--- |
| 2 | 型アノテーションと Pydantic データモデリング | `src/lab_management_system_fastapi/impl/inspection_catalog_impl.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api_base.py` + `src/lab_management_system_fastapi/models/catalog_list_models200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_specs200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_grades200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_brands200_response.py` + `src/lab_management_system_fastapi/models/create_catalog_entry_request.py` + `src/lab_management_system_fastapi/models/update_catalog_entry_request.py` |
| 3 | HTTP プロトコルと RESTful API 設計 | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/samples_api_base.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/apis/test_records_api_base.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `src/lab_management_system_fastapi/models/sample.py` + `src/lab_management_system_fastapi/models/test_record.py` + `src/lab_management_system_fastapi/models/assign_task_request.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 4 | 非同期プログラミングと asyncio | `src/lab_management_system_fastapi/impl/summary_impl.py` + `src/lab_management_system_fastapi/apis/summary_api.py` + `src/lab_management_system_fastapi/apis/summary_api_base.py` + `src/lab_management_system_fastapi/models/summary_column.py` + `src/lab_management_system_fastapi/models/summary_data.py` + `tests/test_summary.py` |
| 5 | 依存性注入の考え方 | `src/lab_management_system_fastapi/impl/auth_impl.py` + `src/lab_management_system_fastapi/impl/security.py` + `src/lab_management_system_fastapi/impl/directory.py` + `src/lab_management_system_fastapi/impl/menu_cache.py` + `src/lab_management_system_fastapi/impl/saas_client.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` + `src/lab_management_system_fastapi/models/auth_context.py` + `src/lab_management_system_fastapi/models/menu_node.py` |
| 6 | テスト基盤 pytest | `tests/conftest.py` + `tests/test_contracts_receipts.py` |
| 8 | 最初の FastAPI サービス | `src/lab_management_system_fastapi/app.py` |
| 9 | ルーティングとパラメータバリデーション | `src/lab_management_system_fastapi/impl/inspection_catalog_impl.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api.py` + `src/lab_management_system_fastapi/apis/inspection_catalog_api_base.py` + `src/lab_management_system_fastapi/models/catalog_list_models200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_specs200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_grades200_response.py` + `src/lab_management_system_fastapi/models/catalog_list_brands200_response.py` + `src/lab_management_system_fastapi/models/create_catalog_entry_request.py` + `src/lab_management_system_fastapi/models/update_catalog_entry_request.py` |
| 16 | SQLAlchemy 2.0 データモデリング | `src/lab_management_system_fastapi/entities.py` + `src/lab_management_system_fastapi/impl/contracts_impl.py` + `src/lab_management_system_fastapi/models/contract.py` |
| 20 | キャッシュ層の設計 | `src/lab_management_system_fastapi/impl/directory.py` + `src/lab_management_system_fastapi/impl/menu_cache.py` + `src/lab_management_system_fastapi/impl/security.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` |
| 22 | データ層テスト戦略 | `tests/conftest.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 23 | 設定管理と Twelve-Factor | `deploy/lab-management-system-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 25 | コントラクトガバナンスと OpenAPI ガバナンス | `openapitools.json` |
| 26 | コンテナ化 Docker | `Dockerfile` + `pyproject.toml` |
| 27 | CI/CD パイプライン | `pyproject.toml` + `.github/workflows/ci.yml` |
| 28 | デプロイトポロジとプロセスモデル | `deploy/lab-management-system-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 31 | SSO シングルサインオン（2 プロジェクト統合） | `src/lab_management_system_fastapi/impl/saas_client.py` + `src/lab_management_system_fastapi/impl/auth_impl.py` + `src/lab_management_system_fastapi/apis/auth_api.py` + `src/lab_management_system_fastapi/apis/auth_api_base.py` |
| 32 | OAuth2 クライアントとトークンガバナンス | `src/lab_management_system_fastapi/impl/saas_client.py` |
| 33 | WebSocket リアルタイム通信 | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/models/receipt_result.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `tests/test_contracts_receipts.py` |
| 34 | バックグラウンドタスクとメッセージキューの掘り下げ | `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `tests/test_contracts_receipts.py` |
| 36 | 全文検索 | `src/lab_management_system_fastapi/impl/contracts_impl.py` + `src/lab_management_system_fastapi/apis/contracts_api.py` + `src/lab_management_system_fastapi/apis/contracts_api_base.py` + `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/entities.py` + `tests/test_contracts_receipts.py` |
| 37 | 高可用性と障害ドリル | `deploy/lab-management-system-fastapi.sh` |
| 38 | 仕上げの振り返りとケイパビリティマップ | `README.md` + `PLAN.md` |

### 書2《MCP 从入门到项目实践》（MCP 入門から実践へ）（第1巻—第2巻—第3巻—第5巻）

- 書籍位置づけ：xr-know-027、第 1、2、3、4、5、6、7、8、9、10、11、12、13、14、15、16、17、18、19、20、21、22、23、31、33、34 章の本文コードブロックが本リポジトリの `source=` アンカーに紐付け
- 関連バージョン：`v0.1.6-20261210`（registry 凍結タグ、コードはこれを基準とする）

| 章 | 章題 | 対応ソースファイル |
| :--- | :--- | :--- |
| 1 | なぜ MCP が必要か：Agent とツールの M×N 問題 | — |
| 2 | MCP アーキテクチャ概観：Host/Client/Server の 3 ロール | — |
| 3 | プロトコルの 3 大プリミティブ：tools/resources/prompts | — |
| 4 | 最初の MCP Server：FastMCP 入門 | — |
| 5 | 実際のクライアント接続 | — |
| 6 | stdio トランスポートの深掘りとデバッグ手法 | — |
| 7 | 第1巻仕上げ：hello-world からエンジニアリングまでの課題リスト | — |
| 8 | JSON-RPC とプロトコルメッセージ層 | — |
| 9 | Streamable HTTP と SSE トランスポート | — |
| 10 | セッションとライフサイクル管理 | — |
| 11 | 能力ネゴシエーションとプロトコルバージョン | — |
| 12 | tools 応用：スキーマ設計とエラー返却 | — |
| 13 | resources と prompts の応用 | — |
| 14 | 認証とセキュリティ：OAuth と最小権限 | — |
| 15 | プロジェクトツアー：ラボ管理システムを知る | `src/lab_management_system_fastapi/app.py` + `src/lab_management_system_fastapi/entities.py` + `tests/conftest.py` |
| 16 | 接入面の設計：どの業務が MCP 化に値するか | `src/lab_management_system_fastapi/apis/contracts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/samples_api.py` |
| 17 | 最初のツール群：サンプル照会 | `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/models/sample.py` |
| 18 | 検査レコード流転ツール：書き込み系ツールのトランザクションと冪等性 | `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/models/test_records_set_verdict_request.py` |
| 19 | resources：統計レポート | `src/lab_management_system_fastapi/impl/summary_impl.py` + `src/lab_management_system_fastapi/apis/summary_api.py` + `src/lab_management_system_fastapi/models/summary_data.py` |
| 20 | エラーハンドリングとオブザーバビリティ | `src/lab_management_system_fastapi/impl/errors.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` |
| 21 | MCP Server のテスト | `tests/conftest.py` + `tests/test_flow_test_records.py` |
| 22 | prompts：ドメインプロンプトテンプレート | `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` |
| 23 | プロジェクト1仕上げ：検査フロー 1 本の全体振り返り | — |
| 31 | 性能と並行性 | — |
| 33 | CI とコード品質 | — |
| 34 | REST から MCP への移行方法論 | `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/summary_api.py` |

### 書3《RAG 从入门到项目实践》（RAG 入門から実践へ）（第3巻—第5巻）

- 書籍位置づけ：xr-know-028、第 14、15、26 章の本文コードブロックが本リポジトリの `source=` アンカーに紐付け
- 関連バージョン：`v0.1.6-20261210`（registry 凍結タグ、コードはこれを基準とする）

| 章 | 章題 | 対応ソースファイル |
| :--- | :--- | :--- |
| 14 | lab ケースその1：ラボ管理システムの規程 QA | — |
| 15 | lab ケースその2：構造化・非構造化ハイブリッド検索 | `src/lab_management_system_fastapi/impl/config.py` + `src/lab_management_system_fastapi/impl/context.py` + `src/lab_management_system_fastapi/impl/errors.py` + `src/lab_management_system_fastapi/impl/receipts_impl.py` + `src/lab_management_system_fastapi/impl/test_records_impl.py` + `src/lab_management_system_fastapi/apis/receipts_api.py` + `src/lab_management_system_fastapi/apis/receipts_api_base.py` + `src/lab_management_system_fastapi/apis/samples_api.py` + `src/lab_management_system_fastapi/apis/samples_api_base.py` + `src/lab_management_system_fastapi/apis/test_records_api.py` + `src/lab_management_system_fastapi/apis/test_records_api_base.py` + `src/lab_management_system_fastapi/models/create_sample_receipt_request.py` + `src/lab_management_system_fastapi/models/create_sample_request.py` + `src/lab_management_system_fastapi/models/create_test_record_request.py` + `src/lab_management_system_fastapi/models/receipt_result.py` + `src/lab_management_system_fastapi/models/receipts_list_receipts200_response.py` + `src/lab_management_system_fastapi/models/sample.py` + `src/lab_management_system_fastapi/models/sample_receipt.py` + `src/lab_management_system_fastapi/models/samples_list_samples200_response.py` + `src/lab_management_system_fastapi/models/test_record.py` + `src/lab_management_system_fastapi/models/test_records_list_test_records200_response.py` + `src/lab_management_system_fastapi/models/test_records_set_verdict_request.py` + `src/lab_management_system_fastapi/models/update_sample_ext_request.py` + `src/lab_management_system_fastapi/models/update_sample_receipt_request.py` + `src/lab_management_system_fastapi/models/update_sample_request.py` + `src/lab_management_system_fastapi/models/update_test_record_request.py` + `tests/test_contracts_receipts.py` + `tests/test_flow_test_records.py` |
| 26 | 評価回帰ゲート：すべての変更を比較可能に | — |

## クイックリンク

- [CLAUDE.md](CLAUDE.md) — 開発規約とコーディング規範
- [システムアーキテクチャ](docs/ARCHITECTURE.md) — 構造 / 境界 / データフロー / 意思決定
- [機能仕様](docs/functions/function-tree.md) — 機能名・説明・受入基準
- [今後の開発計画](PLAN.md) — TODO とイテレーション方針
- [変更履歴](CHANGELOG.md) — バージョンごとの変更記録
