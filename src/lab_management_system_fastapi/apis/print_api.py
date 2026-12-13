# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from lab_management_system_fastapi.apis.print_api_base import BasePrintApi
import lab_management_system_fastapi.impl

from fastapi import (  # noqa: F401
    APIRouter,
    Body,
    Cookie,
    Depends,
    Form,
    Header,
    HTTPException,
    Path,
    Query,
    Response,
    Security,
    status,
)

from lab_management_system_fastapi.models.extra_models import TokenModel  # noqa: F401
from pydantic import StrictBytes, StrictStr
from typing import List, Tuple, Union
from lab_management_system_fastapi.models.print_field_schema_mismatch_error import PrintFieldSchemaMismatchError
from lab_management_system_fastapi.models.print_forbidden_error import PrintForbiddenError
from lab_management_system_fastapi.models.print_render_request import PrintRenderRequest
from lab_management_system_fastapi.models.print_template_manifest_item import PrintTemplateManifestItem
from lab_management_system_fastapi.models.print_template_not_found_error import PrintTemplateNotFoundError
from lab_management_system_fastapi.models.print_template_schema import PrintTemplateSchema
from lab_management_system_fastapi.models.print_unauthorized_error import PrintUnauthorizedError


router = APIRouter()

ns_pkg = lab_management_system_fastapi.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/api/print/render",
    responses={
        200: {"model": bytes, "description": "render 成功响应：application/pdf 二进制（拍平成品 PDF 字节流）。"},
        400: {"model": PrintFieldSchemaMismatchError, "description": "字段键对账失败（缺键/多键对称差；400 锁形，附缺失键清单）。"},
        401: {"model": PrintUnauthorizedError, "description": "Bearer 缺失/无效/不可解析（resource server entry point；401 锁形）。"},
        403: {"model": PrintForbiddenError, "description": "token 有效但缺 tenant_id claim（requireTenant 短路；403 锁形）。"},
        404: {"model": PrintTemplateNotFoundError, "description": "未知模板码（render/schema 共用；404 锁形）。"},
    },
    tags=["print"],
    response_model_by_alias=True,
)
async def print_render_print(
    print_render_request: PrintRenderRequest = Body(None, description=""),
) -> bytes:
    if not BasePrintApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BasePrintApi.subclasses[0]().print_render_print(print_render_request)


@router.get(
    "/api/print/templates",
    responses={
        200: {"model": List[PrintTemplateManifestItem], "description": "The request has succeeded."},
        401: {"model": PrintUnauthorizedError, "description": "Bearer 缺失/无效/不可解析（resource server entry point；401 锁形）。"},
        403: {"model": PrintForbiddenError, "description": "token 有效但缺 tenant_id claim（requireTenant 短路；403 锁形）。"},
    },
    tags=["print"],
    response_model_by_alias=True,
)
async def print_list_print_templates(
) -> List[PrintTemplateManifestItem]:
    if not BasePrintApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BasePrintApi.subclasses[0]().print_list_print_templates()


@router.get(
    "/api/print/templates/{code}/schema",
    responses={
        200: {"model": PrintTemplateSchema, "description": "The request has succeeded."},
        401: {"model": PrintUnauthorizedError, "description": "Bearer 缺失/无效/不可解析（resource server entry point；401 锁形）。"},
        403: {"model": PrintForbiddenError, "description": "token 有效但缺 tenant_id claim（requireTenant 短路；403 锁形）。"},
        404: {"model": PrintTemplateNotFoundError, "description": "未知模板码（render/schema 共用；404 锁形）。"},
    },
    tags=["print"],
    response_model_by_alias=True,
)
async def print_get_print_template_schema(
    code: StrictStr = Path(..., description=""),
) -> PrintTemplateSchema:
    if not BasePrintApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BasePrintApi.subclasses[0]().print_get_print_template_schema(code)
