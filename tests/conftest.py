"""仓专属 fixtures 的 conftest。

批2（REQ-2026-003）增补：L4 打 PG 真库 scratch 库 ``lab_fastapi_scratch``
（镜像 saas fastapi conftest 配方：DROP→CREATE→create_all→收工 DROP，
fail-fast 在 fixture 内不在 import 期——trace collect-only 不碰 env）。

5.126 拆分重构：trace 钩子迁 tests/harness_trace.py（harness 机器件，sync 面），
本文件仓专属 fixtures——命名导入把 hook 挂进 pytest。
"""

from __future__ import annotations

import os
from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine, make_url

from lab_management_system_fastapi.app import create_app
from lab_management_system_fastapi.entities import (
    Base,
)
from lab_management_system_fastapi.impl.config import AppConfig, normalize_database_url
from tests.harness_trace import (  # noqa: F401 —— hook 命名导入进本命名空间供 pytest 挂载
    pytest_collection_modifyitems,
    pytest_configure,
)

SCRATCH_DB = "lab_fastapi_scratch"

# 家族 dev 签名密钥（九仓共享 dev-key-32-bytes-minimum-length!，LabJwtSigner javadoc 参照）
TEST_KEY = "dev-key-32-bytes-minimum-length!"
ISSUER = "lab-management-fastapi"
DEV_PASSWORD = "dev123456"


def make_config() -> AppConfig:
    return AppConfig(
        database_url="postgresql://lab:pw@localhost:5432/lab_unused_tests",
        jwt_signing_key=TEST_KEY,
        jwt_issuer=ISSUER,
        jwt_ttl_seconds=3600,
        jwt_refresh_ttl_seconds=604800,
        saas_base_url="http://saas.test:5107",
        sso_login_url="",  # 空 = 回落 saas_base_url（springboot effectiveLoginUrl 家族语义）
        saas_client_id="lab-management",
        saas_client_secret="lab-secret",
        saas_default_tenant_id="TENANT-001",
        sso_callback_redirect="http://lab.test:5202",
        saas_service_user="alice",
        saas_service_password=DEV_PASSWORD,
        saas_service_client_id="lab-management",
        cors_allowed_origins="http://localhost:5201,http://localhost:5202",
    )


def _sql_exec(engine: Engine, statement: str) -> None:
    """DDL 专用（CREATE/DROP DATABASE 不能进事务块）：AUTOCOMMIT 直发。"""
    with engine.connect().execution_options(isolation_level="AUTOCOMMIT") as conn:
        conn.execute(text(statement))


def _scratch_urls() -> tuple[object, object]:
    """fail-fast 在 fixture 内而非 import 期：pytest 收集（trace collect-only）不碰 env。"""
    raw = os.environ.get("DATABASE_URL")
    if raw is None or raw == "":
        raise RuntimeError(
            "env DATABASE_URL required —— L4 打 PG 真库（scratch 库与其同服务器）；"
            "gate 表驱动注入 lab_test URL（L4_DB_INJECT_REPOS，2026-09-30 人裁），"
            "手工跑先显式 export（suite 硬规则 §1）"
        )
    server = make_url(normalize_database_url(raw))
    # scratch 与测试库同服务器：借 DATABASE_URL 的 host/凭据，库名换成 scratch
    return server.set(database="postgres"), server.set(database=SCRATCH_DB)


@pytest.fixture(scope="session")
def scratch_engine() -> Iterator[Engine]:
    """每轮测试独占 scratch 库：DROP→CREATE→真实 schema create_all→收工 DROP。

    WITH (FORCE) 兜底上次异常退出残留的连接（PG 13+）。
    """
    admin_url, scratch_url = _scratch_urls()  # fail-fast：无 DATABASE_URL 即红
    admin = create_engine(admin_url)
    _sql_exec(admin, f'DROP DATABASE IF EXISTS "{SCRATCH_DB}" WITH (FORCE)')
    _sql_exec(admin, f'CREATE DATABASE "{SCRATCH_DB}"')
    engine = create_engine(scratch_url, pool_pre_ping=True)
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()
    _sql_exec(admin, f'DROP DATABASE "{SCRATCH_DB}" WITH (FORCE)')
    admin.dispose()


def _seed(conn: object) -> None:
    """B3 FK parent rows: none needed here (REQ-2026-044 batch2, ADR-0061).

    M06/M04 seeds retired with the surface removal; B3 FK parents
    (report names / inspection parameters) are inserted per-test via the
    raw-SQL helpers (_mk_category / _mk_parameter / _mk_report_name),
    idempotent ON CONFLICT (code) DO NOTHING.
    """
    _ = conn
    return None


def _truncate_all(engine: Engine) -> None:
    tables = ", ".join(f'"{t}"' for t in sorted(Base.metadata.tables))
    with engine.begin() as conn:
        conn.execute(text(f"TRUNCATE {tables} RESTART IDENTITY CASCADE"))


@pytest.fixture()
def db_client(scratch_engine: Engine) -> Iterator[TestClient]:
    """每测试独占数据：TRUNCATE → 种子 → create_app(engine 注入) → ASGI 直连。

    saas 簇 fake 注入 app.state 缝（login 链路拉菜单快照用；SSO 真连归批6 live）。
    """
    from tests.test_auth_batch1 import FakeSaasAuth, FakeSaasMe

    _truncate_all(scratch_engine)
    with scratch_engine.begin() as conn:
        _seed(conn)
    app = create_app(make_config(), engine=scratch_engine)
    app.state.saas_auth = FakeSaasAuth()
    app.state.saas_me = FakeSaasMe()
    client = TestClient(app)
    yield client
    client.close()


@pytest.fixture()
def bearer(db_client: TestClient) -> str:
    """登录 alice 换 Bearer token（密码登录链路：directory + fake saas 菜单快照）。"""
    resp = db_client.post("/api/auth/login", json={"username": "alice", "password": "dev123456"})
    assert resp.status_code == 200, resp.text
    token: str = resp.json()["token"]
    return token
