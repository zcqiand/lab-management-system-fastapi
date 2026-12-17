"""CT 基准对齐 red-first：真库 timestamptz 形状兼容（REQ-2026-046 双闸解堵批）。

CI contract-baseline（lab_p2_test = shared drizzle migrate 建库）里
contracts/sample_receipts/samples/test_records 的 created_at/updated_at 是
timestamptz，DBAPI（psycopg2）回 datetime；而 pytest scratch（entities create_all）
把同名列建成 TEXT 回 str。两世界分叉 ⇒ DTO StrictStr 校验炸 / summary
startswith 炸 ⇒ CT 侧 GET list 全 500 + POST contracts/receipts/samples 500
（25 红同一根因，nextjs oracle 全绿）。

本文件把 scratch 的四张业务表 DROP 后按 shared drizzle 0000_target_ddl.sql 的
真库形状（timestamptz + jsonb 默认值）重建，打与 CT 同形的写/读端点，钉住
「datetime 值 → 家族 ISO 字符串」兼容面；收工还原 entities 形状，其余测试
不受影响。

镜像场景：_mk_contract/_mk_receipt/_mk_sample/_mk_record 走 API create
（test_contracts_receipts / test_flow_test_records 同款零种子依赖）。
"""

from __future__ import annotations

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text as sa_text

from lab_management_system_fastapi.entities import Base

_OK = 200

# ----------------------------------------------------------------------
# 真库形状（shared drizzle 0000_target_ddl.sql 子集——业务列 + 时间戳列类型 +
# 默认值；CHECK/索引与 CT 500 无关省略，FK 保留真语义）
# ----------------------------------------------------------------------

_DDL_CONTRACTS = """
CREATE TABLE contracts (
  id text PRIMARY KEY,
  contract_code text NOT NULL,
  client_unit text NOT NULL,
  project_name text NOT NULL,
  project_location text,
  construction_unit text NOT NULL,
  inspection_specialty_code text,
  building_unit text,
  supervisor_unit text,
  inspection_person text,
  inspection_phone text,
  witness_unit text NOT NULL,
  witness text NOT NULL,
  witness_phone text,
  contact_person text,
  contact_phone text,
  entrusted_date text,
  status text DEFAULT 'active' NOT NULL,
  created_at timestamptz DEFAULT now() NOT NULL,
  updated_at timestamptz DEFAULT now() NOT NULL,
  tenant_id text NOT NULL
)
"""

_DDL_RECEIPTS = """
CREATE TABLE sample_receipts (
  id text PRIMARY KEY,
  contract_id text NOT NULL REFERENCES contracts(id) ON DELETE RESTRICT,
  commission_code text NOT NULL,
  commission_date text NOT NULL,
  commission_register_code text,
  commission_register_date text,
  category_code text NOT NULL,
  project_name text,
  client_unit text,
  building_unit text,
  supervisor_unit text,
  construction_unit text,
  witness_unit text,
  sampling_location text,
  witness text,
  witness_phone text,
  inspector text,
  inspector_phone text,
  received_by text NOT NULL,
  sample_source text NOT NULL,
  test_category text NOT NULL,
  test_environment text,
  main_equipment text,
  test_operator text,
  test_start_date text,
  test_end_date text,
  original_record_no text,
  retest_mode text DEFAULT 'none' NOT NULL,
  remark text,
  judgment_basis jsonb,
  testing_basis jsonb,
  test_parameters jsonb,
  ext jsonb DEFAULT '{}'::jsonb NOT NULL,
  flow_status text DEFAULT 'receiving' NOT NULL,
  flow_history jsonb DEFAULT '[]'::jsonb NOT NULL,
  last_submitted_by text,
  assignee_id text,
  assignee_name text,
  planned_test_date text,
  report_code text,
  report_date text,
  conclusion text,
  result text,
  issued_at timestamptz,
  created_at timestamptz DEFAULT now() NOT NULL,
  updated_at timestamptz DEFAULT now() NOT NULL,
  tenant_id text NOT NULL
)
"""

_DDL_SAMPLES = """
CREATE TABLE samples (
  id text PRIMARY KEY,
  receipt_id text NOT NULL REFERENCES sample_receipts(id) ON DELETE CASCADE,
  sample_code text NOT NULL,
  sample_name text,
  model text,
  specification text,
  grade text,
  brand text,
  manufacturer text,
  structural_part text,
  represent_quantity text,
  sample_quantity text,
  batch_number text,
  supply_unit text,
  arrival_date text,
  sampling_date text,
  ext jsonb DEFAULT '{}'::jsonb NOT NULL,
  remark text,
  created_at timestamptz DEFAULT now() NOT NULL,
  updated_at timestamptz DEFAULT now() NOT NULL,
  tenant_id text NOT NULL
)
"""

_DDL_RECORDS = """
CREATE TABLE test_records (
  id text PRIMARY KEY,
  sample_id text NOT NULL REFERENCES samples(id) ON DELETE CASCADE,
  parameter_code text NOT NULL,
  standard_code text,
  ext jsonb DEFAULT '{}'::jsonb NOT NULL,
  requirement text NOT NULL,
  result text NOT NULL,
  verdict text,
  created_at timestamptz DEFAULT now() NOT NULL,
  updated_at timestamptz DEFAULT now() NOT NULL,
  tenant_id text NOT NULL
)
"""

# 业务表 drop 顺序：FK 子表在前（test_records → samples → sample_receipts → contracts）
_TZ_TABLES = ("test_records", "samples", "sample_receipts", "contracts")
_DDL = (_DDL_CONTRACTS, _DDL_RECEIPTS, _DDL_SAMPLES, _DDL_RECORDS)

# 收工按 entities 定义还原（其余测试活在 TEXT 世界）
_ENTITIES_TABLES = (
    Base.metadata.tables["test_records"],
    Base.metadata.tables["samples"],
    Base.metadata.tables["sample_receipts"],
    Base.metadata.tables["contracts"],
)


@pytest.fixture()
def tz_client(db_client: TestClient) -> Iterator[TestClient]:
    """把 scratch 四张业务表换成真库形状（timestamptz），收工还原 entities 形状。

    同时把 inspection_report_names.ext_fields 摘掉（真库无此列，entities 幻影列
    ——summary 预载全实体 SELECT 即 42703；CT attempt-2 残红根因），收工补回。
    """
    engine = db_client.app.state.engine
    with engine.begin() as conn:
        for t in _TZ_TABLES:
            conn.execute(sa_text(f'DROP TABLE IF EXISTS "{t}" CASCADE'))
        for ddl in _DDL:
            conn.execute(sa_text(ddl))
        conn.execute(
            sa_text("ALTER TABLE inspection_report_names DROP COLUMN IF EXISTS ext_fields")
        )
    yield db_client
    with engine.begin() as conn:
        for t in _TZ_TABLES:
            conn.execute(sa_text(f'DROP TABLE IF EXISTS "{t}" CASCADE'))
        conn.execute(
            sa_text("ALTER TABLE inspection_report_names ADD COLUMN IF NOT EXISTS ext_fields jsonb")
        )
    Base.metadata.create_all(engine, tables=list(_ENTITIES_TABLES))


def _auth(_client: TestClient, token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def _mk_contract(db_client: TestClient, headers: dict[str, str], code: str) -> dict[str, object]:
    resp = db_client.post(
        "/api/contracts",
        json={
            "contractCode": code,
            "clientUnit": f"{code} 委托单位",
            "projectName": f"{code} 工程",
            "constructionUnit": "施工总承包单位",
            "witnessUnit": "见证单位",
            "witness": "见证人甲",
        },
        headers=headers,
    )
    assert resp.status_code == _OK, resp.text
    row: dict[str, object] = resp.json()
    return row


def _mk_receipt(
    db_client: TestClient, headers: dict[str, str], code: str, contract_id: str
) -> dict[str, object]:
    resp = db_client.post(
        "/api/receipts",
        json={
            "contractId": contract_id,
            "commissionCode": code,
            "commissionDate": "2026-12-17",
            "categoryCode": "RN-B4",
            "receivedBy": "收样员甲",
            "sampleSource": "施工现场",
            "testCategory": "混凝土",
        },
        headers=headers,
    )
    assert resp.status_code == _OK, resp.text
    row: dict[str, object] = resp.json()
    return row


def _mk_category(db_client: TestClient, code: str = "RN-B4") -> None:
    with db_client.app.state.engine.begin() as conn:
        conn.execute(
            sa_text(
                "INSERT INTO inspection_report_names (code, name) "
                "VALUES (:c, :n) ON CONFLICT (code) DO NOTHING"
            ),
            {"c": code, "n": code + " name"},
        )


# ----------------------------------------------------------------------
# CT 同形场景（contracts.test / sample-receipts.test / samples.test /
# test-records.test / summary.test 打的面）
# ----------------------------------------------------------------------


def test_contracts_post_list_survive_timestamptz(tz_client: TestClient, bearer: str) -> None:
    headers = _auth(tz_client, bearer)
    row = _mk_contract(tz_client, headers, "C-TZ-1")
    assert isinstance(row["createdAt"], str), row["createdAt"]
    assert isinstance(row["updatedAt"], str), row["updatedAt"]
    lst = tz_client.get("/api/contracts", headers=headers).json()
    assert lst["page"] == 1 and lst["total"] == 1
    assert isinstance(lst["items"][0]["createdAt"], str)


def test_receipts_post_list_survive_timestamptz(tz_client: TestClient, bearer: str) -> None:
    headers = _auth(tz_client, bearer)
    contract = _mk_contract(tz_client, headers, "C-TZ-RC")
    _mk_category(tz_client)
    row = _mk_receipt(tz_client, headers, "RC-TZ-1", contract["id"])
    assert isinstance(row["createdAt"], str), row["createdAt"]
    lst = tz_client.get("/api/receipts", headers=headers).json()
    assert lst["page"] == 1 and lst["total"] == 1


def test_samples_post_list_survive_timestamptz(tz_client: TestClient, bearer: str) -> None:
    headers = _auth(tz_client, bearer)
    contract = _mk_contract(tz_client, headers, "C-TZ-S")
    _mk_category(tz_client)
    receipt = _mk_receipt(tz_client, headers, "RC-TZ-S", contract["id"])
    resp = tz_client.post(
        "/api/samples",
        json={"receiptId": receipt["id"], "sampleCode": "S-TZ-1"},
        headers=headers,
    )
    assert resp.status_code == _OK, resp.text
    assert isinstance(resp.json()["createdAt"], str)
    lst = tz_client.get("/api/samples", headers=headers).json()
    assert lst["page"] == 1 and lst["total"] == 1


def test_test_records_post_list_survive_timestamptz(tz_client: TestClient, bearer: str) -> None:
    headers = _auth(tz_client, bearer)
    contract = _mk_contract(tz_client, headers, "C-TZ-TR")
    _mk_category(tz_client)
    receipt = _mk_receipt(tz_client, headers, "RC-TZ-TR", contract["id"])
    sample = tz_client.post(
        "/api/samples",
        json={"receiptId": receipt["id"], "sampleCode": "S-TZ-TR"},
        headers=headers,
    ).json()
    with tz_client.app.state.engine.begin() as conn:
        conn.execute(
            sa_text(
                "INSERT INTO inspection_parameters (code, name) "
                "VALUES ('PAR-TZ', 'PAR-TZ name') ON CONFLICT (code) DO NOTHING"
            )
        )
    resp = tz_client.post(
        "/api/test-records",
        json={
            "sampleId": sample["id"],
            "parameterCode": "PAR-TZ",
            "requirement": "≥30MPa",
            "result": "35.2",
        },
        headers=headers,
    )
    assert resp.status_code == _OK, resp.text
    assert isinstance(resp.json()["createdAt"], str)
    lst = tz_client.get("/api/test-records", headers=headers).json()
    assert lst["page"] == 1 and lst["total"] == 1


def test_summary_stats_survive_timestamptz(tz_client: TestClient, bearer: str) -> None:
    headers = _auth(tz_client, bearer)
    _mk_contract(tz_client, headers, "C-TZ-SUM")
    _mk_category(tz_client)
    receipt = _mk_receipt(
        tz_client, headers, "RC-TZ-SUM", _mk_contract(tz_client, headers, "C-TZ-SUM2")["id"]
    )
    tz_client.post(
        "/api/samples",
        json={"receiptId": receipt["id"], "sampleCode": "S-TZ-SUM"},
        headers=headers,
    )
    resp = tz_client.get("/api/summary/stats", headers=headers)
    assert resp.status_code == _OK, resp.text
    body = resp.json()
    assert body["contractCount"] == 2
    assert body["sampleCount"] == 1
