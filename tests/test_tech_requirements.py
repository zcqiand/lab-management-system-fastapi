"""批2 技术要求 red-first（M06.F06.I01）：业务三键，平台裸 List。

镜像 lab-springboot TechnicalRequirementService。种子：双行（verified min30
PAR-A / draft min25 PAR-B，异三键）。**无 tenant 面**（2026-11-09 人裁 tech_req
归全局共享、DB 无 tenant_id 列；2026-11-18 账 11 收链追补摘除——nextjs R6-3
同语义：认证但不过滤）；DTO 契约面 tenantId required 但 DB 无列，实现落 ''
占位（挂账人裁）。

契约差异点（REQ 澄清记录，2026-10-01 批6 CT live 修正）：springboot Mapper 缺省
comparison=RequirementComparison.u，wire 值是 "≥"（u/u2 是 Java 枚举对 ≥/≤ 的
转义名）——fastapi 照镜像缺失落 "≥"（旧判「无 'u' 成员缺省 400」误把 Java 名当
wire 值，已废）。valueType/judgmentMode/verificationStatus 契约可空，默认路径
可达（numeric/manual/draft 镜像）。
"""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

_TRIPLE = "/api/technical-requirements/OBJ-01/PAR-A/STD-1"


def _auth(_client: TestClient, token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def _switch(db_client: TestClient, token: str, tenant: str) -> str:
    resp = db_client.post(
        "/api/auth/switch-tenant",
        json={"tenantId": tenant},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert resp.status_code == 200, resp.text
    new: str = resp.json()["token"]
    return new


@pytest.mark.fn("M06.F06.I01")
def test_list_bare_array_and_filters(db_client: TestClient, bearer: str) -> None:
    headers = _auth(db_client, bearer)
    resp = db_client.get("/api/technical-requirements", headers=headers)
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert isinstance(body, list)  # 裸 List
    assert len(body) == 2  # 全局编目：种子双行全可见（2026-11-09 人裁无租户面）
    by_param = {r["inspectionParameterCode"]: r for r in body}
    assert set(by_param) == {"PAR-A", "PAR-B"}
    for row in body:
        assert row["tenantId"] == ""  # DTO 契约面 required 但 DB 无列，'' 占位（挂账人裁）
    verified_row = by_param["PAR-A"]
    assert verified_row["verificationStatus"] == "verified"
    assert verified_row["minValue"] == 30
    assert verified_row["comparison"] == "≥"
    assert verified_row["grade"] == ""  # V020 收链后种子行变体族全 ''（'' 哨兵=不限维度）
    # 四维过滤
    assert (
        len(
            db_client.get(
                "/api/technical-requirements",
                params={"verificationStatus": "draft"},
                headers=headers,
            ).json()
        )
        == 1  # draft 行=PAR-B（draft min25）
    )
    assert (
        len(
            db_client.get(
                "/api/technical-requirements",
                params={"inspectionParameterCode": "PAR-A"},
                headers=headers,
            ).json()
        )
        == 1
    )
    assert (
        db_client.get(
            "/api/technical-requirements",
            params={"judgmentStandardCode": "STD-2"},
            headers=headers,
        ).json()
        == []
    )
    assert (
        len(
            db_client.get(
                "/api/technical-requirements",
                params={"inspectionObjectCode": "OBJ-01", "inspectionParameterCode": "PAR-A"},
                headers=headers,
            ).json()
        )
        == 1
    )


@pytest.mark.fn("M06.F06.I01")
def test_global_catalog_visible_across_tenant_switch(db_client: TestClient, bearer: str) -> None:
    """无租户面（2026-11-09 人裁）：切租户后编目全量可见，行面 tenantId=''。"""
    resp = db_client.get(_TRIPLE, headers=_auth(db_client, bearer))
    assert resp.status_code == 200
    assert resp.json()["tenantId"] == ""  # DTO 占位（挂账人裁）
    assert resp.json()["minValue"] == 30
    # 切租户 → 编目不随 token 租户过滤，种子双行仍全见
    token2 = _switch(db_client, bearer, "TENANT-002")
    resp = db_client.get("/api/technical-requirements", headers=_auth(db_client, token2))
    body = resp.json()
    assert len(body) == 2
    assert {r["inspectionParameterCode"] for r in body} == {"PAR-A", "PAR-B"}
    assert all(r["tenantId"] == "" for r in body)
    # 异三键行（draft min25）三键 GET 可达
    resp = db_client.get(
        "/api/technical-requirements/OBJ-01/PAR-B/STD-1", headers=_auth(db_client, token2)
    )
    assert resp.status_code == 200
    assert resp.json()["minValue"] == 25
    assert resp.json()["verificationStatus"] == "draft"


@pytest.mark.fn("M06.F06.I01")
def test_get_by_triple_key_and_missing_404(db_client: TestClient, bearer: str) -> None:
    resp = db_client.get(_TRIPLE, headers=_auth(db_client, bearer))
    assert resp.status_code == 200
    assert resp.json()["unit"] == "MPa"
    assert resp.json()["clause"] == "6.3.1"
    resp = db_client.get(
        "/api/technical-requirements/OBJ-01/PAR-A/STD-2",
        headers=_auth(db_client, bearer),
    )
    assert resp.status_code == 404


@pytest.mark.fn("M06.F06.I01")
def test_create_defaults_and_comparison_default(db_client: TestClient, bearer: str) -> None:
    headers = _auth(db_client, bearer)
    # comparison 缺失 → 镜像 springboot Mapper 缺省 RequirementComparison.u（wire "≥"）
    # ——2026-10-01 批6 CT live 修正：旧判「契约无 'u' 成员」误把 Java 枚举名当 wire 值
    resp = db_client.post(
        "/api/technical-requirements",
        json={
            "inspectionObjectCode": "OBJ-02",
            "inspectionParameterCode": "PAR-B",
            "judgmentStandardCode": "STD-1",
        },
        headers=headers,
    )
    assert resp.status_code == 200, resp.text
    assert resp.json()["comparison"] == "≥"
    # valueType/judgmentMode/verificationStatus 缺省可达（镜像 numeric/manual/draft）
    resp = db_client.post(
        "/api/technical-requirements",
        json={
            "inspectionObjectCode": "OBJ-02",
            "inspectionParameterCode": "PAR-B",
            "judgmentStandardCode": "STD-1",
            "comparison": "≤",
            "maxValue": 5,
            "unit": "mm",
        },
        headers=headers,
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["tenantId"] == ""  # 无租户面：DTO 占位（挂账人裁）
    assert body["valueType"] == "numeric"
    assert body["judgmentMode"] == "manual"
    assert body["verificationStatus"] == "draft"
    assert body["sortOrder"] == 0
    resp = db_client.get("/api/technical-requirements/OBJ-02/PAR-B/STD-1", headers=headers)
    assert resp.status_code == 200
    assert resp.json()["maxValue"] == 5


@pytest.mark.fn("M06.F06.I01")
def test_create_three_key_body_variants_normalize_to_empty_string(
    db_client: TestClient, bearer: str
) -> None:
    """账 11 收链（V020 PK 扩维镜像）：DB 变体列已 NOT NULL DEFAULT ''（'' 哨兵=
    不限维度）进 8 列 PK、旧 SET NULL 字典 FK 已撤——写 NULL 即 23502 → 500，
    三键 body 五变体必须归一 ''（springboot mapper / aspnetcore ?? "" 同形）。"""
    headers = _auth(db_client, bearer)
    resp = db_client.post(
        "/api/technical-requirements",
        json={
            "inspectionObjectCode": "OBJ-02",
            "inspectionParameterCode": "PAR-C",
            "judgmentStandardCode": "STD-1",
        },
        headers=headers,
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["brand"] == ""
    assert body["model"] == ""
    assert body["spec"] == ""
    assert body["grade"] == ""
    assert body["sieve"] == ""


@pytest.mark.fn("M06.F06.I01")
def test_create_with_variants_keeps_provided_values(db_client: TestClient, bearer: str) -> None:
    headers = _auth(db_client, bearer)
    resp = db_client.post(
        "/api/technical-requirements",
        json={
            "inspectionObjectCode": "OBJ-02",
            "inspectionParameterCode": "PAR-C",
            "judgmentStandardCode": "STD-2",
            "brand": "HRB400",
            "sieve": "4.75-9.5",
        },
        headers=headers,
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["brand"] == "HRB400"
    assert body["sieve"] == "4.75-9.5"
    assert body["model"] == ""  # 未传归一 ''，不写 NULL


@pytest.mark.fn("M06.F06.I01")
def test_update_partial_and_missing_404(db_client: TestClient, bearer: str) -> None:
    headers = _auth(db_client, bearer)
    resp = db_client.put(
        _TRIPLE,
        json={"verificationStatus": "reviewed", "minValue": 35},
        headers=headers,
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["verificationStatus"] == "reviewed"
    assert body["minValue"] == 35
    assert body["valueType"] == "numeric"  # 未提及字段不动
    assert body["comparison"] == "≥"
    assert body["tenantId"] == ""  # 无租户面：DTO 占位（挂账人裁）
    resp = db_client.put(
        "/api/technical-requirements/OBJ-01/PAR-A/STD-2",
        json={"minValue": 1},
        headers=headers,
    )
    assert resp.status_code == 404


@pytest.mark.fn("M06.F06.I01")
def test_delete_204_then_404(db_client: TestClient, bearer: str) -> None:
    headers = _auth(db_client, bearer)
    # 先建（新三键），再删
    resp = db_client.post(
        "/api/technical-requirements",
        json={
            "inspectionObjectCode": "OBJ-02",
            "inspectionParameterCode": "PAR-B",
            "judgmentStandardCode": "STD-3",
            "comparison": "=",
        },
        headers=headers,
    )
    assert resp.status_code == 200
    url = "/api/technical-requirements/OBJ-02/PAR-B/STD-3"
    resp = db_client.delete(url, headers=headers)
    assert resp.status_code == 204
    resp = db_client.delete(url, headers=headers)
    assert resp.status_code == 404
