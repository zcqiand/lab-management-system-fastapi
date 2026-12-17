"""检测能力域共享 helper（REQ-2026-003 T-2）：语义镜像 lab-springboot 公共形状——

- now_iso()   → OffsetDateTime.now(UTC).format(ISO_OFFSET_DATE_TIME) 镜像
- require_login() → 逐端点显式 require_bearer（生成路由无全局鉴权兜底）
- current_tenant_or_default() → TechnicalRequirementService.currentTenantIdOrDefault 镜像

REQ-2026-044 批②（ADR-0061 人裁 2026-12-13）：M06/M04 接口面摘除，能力收敛 rules 仓
（前端直连 5214）——M06/M04 专属 helper（keyword_hit / require_non_blank / get_or_404 /
upsert_junction / unlink_junction）随消费方 impl 退役删除；B3 窄读三件保留。

契约 204 无内容端点（link/unlink/delete）：impl 一律返回 None，200 null 由
组合根中间件按路径收口 204（saas 仓同款——app.py，生成区路由对若干端点只声明
了 204 responses 没声明 status_code）。
"""

from __future__ import annotations

from datetime import UTC, datetime

from lab_management_system_fastapi.impl.context import RequestContext
from lab_management_system_fastapi.impl.security import require_bearer


def now_iso() -> str:
    """springboot nowIso() 镜像：UTC ISO_OFFSET 形（+00:00 后缀，非 Z）。"""
    return datetime.now(UTC).isoformat()


def db_now_utc() -> datetime:
    """2026-12-17 entities regen 收口：timestamptz 列实体现标 DateTime(True)
    （datetime.datetime），写入须 datetime 对象（str 赋值 mypy L3 红）；列
    server_default now() 兜 created_at 缺省，显式写口（updated_at touch、
    新建行 created_at/updated_at）一律 UTC now。"""
    return datetime.now(UTC)


def db_ts_iso(value: str | datetime) -> str:
    """真库 timestamptz 列 DBAPI 回 datetime，DTO StrictStr 校验炸（CT 500 根因，
    REQ-2026-046 双闸解堵）——datetime → ISO 字符串；str 原样透传
    （entities scratch TEXT 世界兼容）。"""
    if isinstance(value, datetime):
        return value.isoformat()
    return value


def db_ts_utc(value: str | datetime | None) -> str:
    """summary todayTestCount 日期窗比较用：datetime → UTC ISO 字符串（真库
    timestamptz 按 server TZ 带偏移回值，先归 UTC 再取日期）；str 原样透传、
    None → 空串（「created_at 存 UTC ISO 配 UTC 今日」原语义保持）。"""
    if isinstance(value, datetime):
        return value.astimezone(UTC).isoformat()
    return str(value or "")


def require_login(ctx: RequestContext) -> dict[str, object]:
    """逐端点显式挂 require_bearer（批1 先例：无全局兜底）。"""
    return require_bearer(ctx, ctx.request.app.state.jwt)


def current_tenant_or_default(ctx: RequestContext, claims: dict[str, object]) -> str:
    """springboot currentTenantIdOrDefaultStatic 镜像：claim tenant_id 非空用之，
    否则 directory 默认租户（ConfigUserDirectory.defaultTenant().getTenantId()，
    = "TENANT-001" 业务码）。2026-10-01 CT live 修正：原走 LAB_SAAS_DEFAULT_TENANT_ID
    env 是 SSO 请求体 body.tenantId 的值源（SaasAuthClient 镜像，saas_client 仍在用），
    不是业务端点租户 fallback——live contracts/technical-requirements 回显 UUID 与
    springboot TENANT-001 分叉即此根因。"""
    claim = claims.get("tenant_id")
    if claim is not None and str(claim).strip():
        return str(claim)
    directory = ctx.request.app.state.directory
    return str(directory.default_tenant().tenant_id)
