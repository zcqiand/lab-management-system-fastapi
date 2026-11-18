"""TechnicalRequirementsApiImpl —— 技术要求面 5 端点实现，语义逐条对照
lab-springboot TechnicalRequirementService（REQ-2026-003 T-3；注释标注参照方法）。

业务三键接口 + 变体族 brand/model/spec/grade/sieve 为 PG 主键（V020，账 11 收链
2026-11-18——shared 0010_red_surge：变体列 NOT NULL DEFAULT ''，'' 哨兵=不限维度；
旧 tech_req_brand/model/grade/spec_fk 四字典 FK 撤、两侧 relationship 同步摘）。
三键 API = 精确命中变体族 '' 行（现库变体行全 ''，行级即族级；变体行族级语义无
消费方，不顺手做——spring 同裁定）。tenant_id 是普通过滤列，所有读写按
currentTenantIdOrDefault() 收口。缺省镜像：valueType=numeric、judgmentMode=
manual、verificationStatus=draft、sortOrder=0。comparison 缺省镜像 springboot
Mapper（RequirementComparison.u，wire 值 "≥"——2026-10-01 CT live 修正）。
"""

from __future__ import annotations

from typing import Any

from lab_management_system_fastapi.apis.technical_requirements_api_base import (
    BaseTechnicalRequirementsApi,
)
from lab_management_system_fastapi.entities import (
    InspectionTechnicalRequirements,
)
from lab_management_system_fastapi.impl.context import get_context
from lab_management_system_fastapi.impl.errors import NotFoundError
from lab_management_system_fastapi.impl.inspection_support import (
    current_tenant_or_default,
    now_iso,
    require_login,
    require_non_blank,
)
from lab_management_system_fastapi.models.requirement_comparison import (
    RequirementComparison,
)
from lab_management_system_fastapi.models.requirement_judgment_mode import (
    RequirementJudgmentMode,
)
from lab_management_system_fastapi.models.requirement_value_type import (
    RequirementValueType,
)
from lab_management_system_fastapi.models.requirement_verification_status import (
    RequirementVerificationStatus,
)
from lab_management_system_fastapi.models.technical_requirement import (
    TechnicalRequirement,
)


def _dto(row: InspectionTechnicalRequirements) -> TechnicalRequirement:
    return TechnicalRequirement(
        tenantId=row.tenant_id,
        inspectionObjectCode=row.inspection_object_code,
        inspectionParameterCode=row.inspection_parameter_code,
        judgmentStandardCode=row.judgment_standard_code,
        conditions=row.conditions,
        valueType=RequirementValueType(row.value_type),
        minValue=row.min_value,
        maxValue=row.max_value,
        targetValue=row.target_value,
        expression=row.expression,
        unit=row.unit,
        comparison=RequirementComparison(row.comparison),
        judgmentMode=RequirementJudgmentMode(row.judgment_mode),
        verificationStatus=RequirementVerificationStatus(row.verification_status),
        clause=row.clause,
        sourcePage=row.source_page,
        sourceHash=row.source_hash,
        brand=row.brand,
        model=row.model,
        grade=row.grade,
        spec=row.spec,
        sieve=row.sieve,
        remark=row.remark,
        sortOrder=row.sort_order,
        createdAt=row.created_at,
        updatedAt=row.updated_at,
    )


class TechnicalRequirementsApiImpl(BaseTechnicalRequirementsApi):
    """M06.F06：技术要求 CRUD（三键 + tenant 收口，平台裸 List）。"""

    async def technical_requirements_list_technical_requirements(
        self,
        inspection_object_code: str | None,
        inspection_parameter_code: str | None,
        judgment_standard_code: str | None,
        verification_status: str | None,
    ) -> list[TechnicalRequirement]:
        ctx = get_context()
        claims = require_login(ctx)
        tenant = current_tenant_or_default(ctx, claims)
        rows = (
            ctx.session.query(InspectionTechnicalRequirements)
            .filter(InspectionTechnicalRequirements.tenant_id == tenant)
            .order_by(
                InspectionTechnicalRequirements.sort_order,
                InspectionTechnicalRequirements.inspection_object_code,
                InspectionTechnicalRequirements.inspection_parameter_code,
                InspectionTechnicalRequirements.judgment_standard_code,
                InspectionTechnicalRequirements.brand,
                InspectionTechnicalRequirements.model,
                InspectionTechnicalRequirements.spec,
                InspectionTechnicalRequirements.grade,
                InspectionTechnicalRequirements.sieve,
            )
            .all()
        )
        if inspection_object_code is not None:
            rows = [r for r in rows if r.inspection_object_code == inspection_object_code]
        if inspection_parameter_code is not None:
            rows = [r for r in rows if r.inspection_parameter_code == inspection_parameter_code]
        if judgment_standard_code is not None:
            rows = [r for r in rows if r.judgment_standard_code == judgment_standard_code]
        if verification_status is not None:
            rows = [r for r in rows if r.verification_status == verification_status]
        return [_dto(r) for r in rows]

    async def technical_requirements_create_technical_requirement(
        self, create_technical_requirement_request: Any
    ) -> TechnicalRequirement:
        ctx = get_context()
        claims = require_login(ctx)
        tenant = current_tenant_or_default(ctx, claims)
        body = create_technical_requirement_request
        require_non_blank(
            inspection_object_code=body.inspection_object_code,
            inspection_parameter_code=body.inspection_parameter_code,
            judgment_standard_code=body.judgment_standard_code,
        )
        # springboot Mapper 镜像：comparison 缺失落 RequirementComparison.u。
        # wire 值是 "≥"（Java 枚举名 u/u2 是 codegen 对 ≥/≤ 的转义名——2026-10-01
        # CT live 修正：原判「'u' 在契约枚举不可表达，缺失 400」误把 Java 名当
        # wire 值；wire 值 ≥ 可表达，缺省照镜像落 ≥）。
        comparison = body.comparison if body.comparison is not None else "≥"
        # V020（账 11 收链）：变体列 NOT NULL DEFAULT ''——null 归一 ''（'' 哨兵=
        # 不限维度），写 null 即 23502 → 500（springboot mapper / nextjs 同形）。
        variants = {
            name: getattr(body, name) if getattr(body, name) is not None else ""
            for name in ("brand", "model", "spec", "grade", "sieve")
        }
        session = ctx.session
        now = now_iso()
        # dup 预查 3→8 键（8 元组 identity）：同 3 键不同变体组合 = 不同行。
        row = session.get(
            InspectionTechnicalRequirements,
            (
                body.inspection_object_code,
                body.inspection_parameter_code,
                body.judgment_standard_code,
                variants["brand"],
                variants["model"],
                variants["spec"],
                variants["grade"],
                variants["sieve"],
            ),
        )
        defaults = {
            "value_type": body.value_type or "numeric",
            "judgment_mode": body.judgment_mode or "manual",
            "verification_status": body.verification_status or "draft",
            "sort_order": body.sort_order if body.sort_order is not None else 0,
        }
        if row is None:
            row = InspectionTechnicalRequirements(
                inspection_object_code=body.inspection_object_code,
                inspection_parameter_code=body.inspection_parameter_code,
                judgment_standard_code=body.judgment_standard_code,
                tenant_id=tenant,
                conditions=body.conditions,
                min_value=body.min_value,
                max_value=body.max_value,
                target_value=body.target_value,
                expression=body.expression,
                unit=body.unit,
                comparison=comparison,
                clause=body.clause,
                source_page=body.source_page,
                source_hash=body.source_hash,
                **variants,
                remark=body.remark,
                created_at=now,
                updated_at=now,
                **defaults,
            )
            session.add(row)
        else:
            # JPA merge 镜像：同 8 键覆盖全部载荷字段（含 None）+ tenant 归当前。
            row.tenant_id = tenant
            row.conditions = body.conditions
            row.min_value = body.min_value
            row.max_value = body.max_value
            row.target_value = body.target_value
            row.expression = body.expression
            row.unit = body.unit
            row.comparison = comparison
            row.clause = body.clause
            row.source_page = body.source_page
            row.source_hash = body.source_hash
            row.brand = variants["brand"]
            row.model = variants["model"]
            row.grade = variants["grade"]
            row.spec = variants["spec"]
            row.sieve = variants["sieve"]
            row.remark = body.remark
            for name, value in defaults.items():
                setattr(row, name, value)
            row.updated_at = now
        session.commit()
        session.refresh(row)
        return _dto(row)

    def _scoped_row(self, ctx: Any, claims: dict[str, object], o: str, p: str, s: str) -> Any:
        """三键 + tenant 双重定位；miss（含他人租户行）→ 404（隔离语义）。

        三键 API = 精确命中变体族 '' 行（8 元组 identity，brand/model/spec/grade/
        sieve 传 ''——V020 '' 哨兵=不限维度，spring IdClass 便利构造子同裁定）。
        """
        tenant = current_tenant_or_default(ctx, claims)
        row = ctx.session.get(
            InspectionTechnicalRequirements,
            (o, p, s, "", "", "", "", ""),
        )
        if row is None or row.tenant_id != tenant:
            raise NotFoundError(f"technical requirement not found: {o}/{p}/{s}")
        return row

    async def technical_requirements_get_technical_requirement(
        self,
        inspection_object_code: str,
        inspection_parameter_code: str,
        judgment_standard_code: str,
    ) -> TechnicalRequirement:
        ctx = get_context()
        claims = require_login(ctx)
        row = self._scoped_row(
            ctx, claims, inspection_object_code, inspection_parameter_code, judgment_standard_code
        )
        return _dto(row)

    async def technical_requirements_update_technical_requirement(
        self,
        inspection_object_code: str,
        inspection_parameter_code: str,
        judgment_standard_code: str,
        update_technical_requirement_request: Any,
    ) -> TechnicalRequirement:
        ctx = get_context()
        claims = require_login(ctx)
        row = self._scoped_row(
            ctx, claims, inspection_object_code, inspection_parameter_code, judgment_standard_code
        )
        body = update_technical_requirement_request
        partial = {
            name: getattr(body, name)
            for name in (
                "conditions",
                "value_type",
                "min_value",
                "max_value",
                "target_value",
                "expression",
                "unit",
                "comparison",
                "judgment_mode",
                "verification_status",
                "clause",
                "source_page",
                "source_hash",
                "brand",
                "model",
                "grade",
                "spec",
                "sieve",
                "remark",
                "sort_order",
            )
            if getattr(body, name) is not None
        }
        # 空载荷 no-op 200 镜像（springboot applyUpdate 全 null 跳过 → save 空变更）：
        # CT live 用契约外字段（requirement）做 PUT 探针，springboot Jackson 未知字段
        # 忽略 → 200；2026-10-01 修正：去掉 impl 自加的空载荷 400（springboot 无此校验）
        for name, value in partial.items():
            setattr(row, name, value)
        row.updated_at = now_iso()
        ctx.session.commit()
        ctx.session.refresh(row)
        return _dto(row)

    async def technical_requirements_delete_technical_requirement(
        self,
        inspection_object_code: str,
        inspection_parameter_code: str,
        judgment_standard_code: str,
    ) -> None:
        ctx = get_context()
        claims = require_login(ctx)
        row = self._scoped_row(
            ctx, claims, inspection_object_code, inspection_parameter_code, judgment_standard_code
        )
        ctx.session.delete(row)
        ctx.session.commit()
