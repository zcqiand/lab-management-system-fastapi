# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from lab_management_system_fastapi.apis.report_name_interfaces_api_base import BaseReportNameInterfacesApi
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
from pydantic import StrictInt, StrictStr
from typing import Any, Optional
from lab_management_system_fastapi.models.create_report_name_interface_request import CreateReportNameInterfaceRequest
from lab_management_system_fastapi.models.error_response import ErrorResponse
from lab_management_system_fastapi.models.report_name_interface import ReportNameInterface
from lab_management_system_fastapi.models.report_name_interface_link import ReportNameInterfaceLink
from lab_management_system_fastapi.models.report_name_interfaces_list_report_name_interface_links200_response import ReportNameInterfacesListReportNameInterfaceLinks200Response
from lab_management_system_fastapi.models.report_name_interfaces_list_report_name_interfaces200_response import ReportNameInterfacesListReportNameInterfaces200Response
from lab_management_system_fastapi.models.report_name_interfaces_unlink_report_name_interface_request import ReportNameInterfacesUnlinkReportNameInterfaceRequest
from lab_management_system_fastapi.models.update_report_name_interface_request import UpdateReportNameInterfaceRequest


router = APIRouter()

ns_pkg = lab_management_system_fastapi.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.get(
    "/api/report-name-interfaces",
    responses={
        200: {"model": ReportNameInterfacesListReportNameInterfaces200Response, "description": "The request has succeeded."},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["report-name-interfaces"],
    response_model_by_alias=True,
)
async def report_name_interfaces_list_report_name_interfaces(
    page: Optional[StrictInt] = Query(None, description="", alias="page"),
    page_size: Optional[StrictInt] = Query(None, description="", alias="pageSize"),
    keyword: Optional[StrictStr] = Query(None, description="", alias="keyword"),
) -> ReportNameInterfacesListReportNameInterfaces200Response:
    """分页：当前实现仅回显不切片，参照实现返回全量，无分页语义（pageSize 同）。"""
    if not BaseReportNameInterfacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseReportNameInterfacesApi.subclasses[0]().report_name_interfaces_list_report_name_interfaces(page, page_size, keyword)


@router.post(
    "/api/report-name-interfaces",
    responses={
        200: {"model": ReportNameInterface, "description": "The request has succeeded."},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["report-name-interfaces"],
    response_model_by_alias=True,
)
async def report_name_interfaces_create_report_name_interface(
    create_report_name_interface_request: CreateReportNameInterfaceRequest = Body(None, description=""),
) -> ReportNameInterface:
    if not BaseReportNameInterfacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseReportNameInterfacesApi.subclasses[0]().report_name_interfaces_create_report_name_interface(create_report_name_interface_request)


@router.get(
    "/api/report-name-interfaces/links",
    responses={
        200: {"model": ReportNameInterfacesListReportNameInterfaceLinks200Response, "description": "The request has succeeded."},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["report-name-interfaces"],
    response_model_by_alias=True,
)
async def report_name_interfaces_list_report_name_interface_links(
    report_name_code: Optional[StrictStr] = Query(None, description="", alias="reportNameCode"),
    report_name_interface_code: Optional[StrictStr] = Query(None, description="", alias="reportNameInterfaceCode"),
) -> ReportNameInterfacesListReportNameInterfaceLinks200Response:
    if not BaseReportNameInterfacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseReportNameInterfacesApi.subclasses[0]().report_name_interfaces_list_report_name_interface_links(report_name_code, report_name_interface_code)


@router.post(
    "/api/report-name-interfaces/links",
    responses={
        204: {"description": "There is no content to send for this request, but the headers may be useful. "},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["report-name-interfaces"],
    response_model_by_alias=True,
)
async def report_name_interfaces_link_report_name_interface(
    report_name_interface_link: ReportNameInterfaceLink = Body(None, description=""),
) -> None:
    if not BaseReportNameInterfacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseReportNameInterfacesApi.subclasses[0]().report_name_interfaces_link_report_name_interface(report_name_interface_link)


@router.delete(
    "/api/report-name-interfaces/links",
    responses={
        204: {"description": "There is no content to send for this request, but the headers may be useful. "},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["report-name-interfaces"],
    response_model_by_alias=True,
)
async def report_name_interfaces_unlink_report_name_interface(
    report_name_interfaces_unlink_report_name_interface_request: ReportNameInterfacesUnlinkReportNameInterfaceRequest = Body(None, description=""),
) -> None:
    if not BaseReportNameInterfacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseReportNameInterfacesApi.subclasses[0]().report_name_interfaces_unlink_report_name_interface(report_name_interfaces_unlink_report_name_interface_request)


@router.get(
    "/api/report-name-interfaces/{code}",
    responses={
        200: {"model": ReportNameInterface, "description": "The request has succeeded."},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["report-name-interfaces"],
    response_model_by_alias=True,
)
async def report_name_interfaces_get_report_name_interface(
    code: StrictStr = Path(..., description=""),
) -> ReportNameInterface:
    if not BaseReportNameInterfacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseReportNameInterfacesApi.subclasses[0]().report_name_interfaces_get_report_name_interface(code)


@router.put(
    "/api/report-name-interfaces/{code}",
    responses={
        200: {"model": ReportNameInterface, "description": "The request has succeeded."},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["report-name-interfaces"],
    response_model_by_alias=True,
)
async def report_name_interfaces_update_report_name_interface(
    code: StrictStr = Path(..., description=""),
    update_report_name_interface_request: UpdateReportNameInterfaceRequest = Body(None, description=""),
) -> ReportNameInterface:
    if not BaseReportNameInterfacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseReportNameInterfacesApi.subclasses[0]().report_name_interfaces_update_report_name_interface(code, update_report_name_interface_request)


@router.delete(
    "/api/report-name-interfaces/{code}",
    responses={
        204: {"description": "There is no content to send for this request, but the headers may be useful. "},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["report-name-interfaces"],
    response_model_by_alias=True,
)
async def report_name_interfaces_delete_report_name_interface(
    code: StrictStr = Path(..., description=""),
) -> None:
    if not BaseReportNameInterfacesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseReportNameInterfacesApi.subclasses[0]().report_name_interfaces_delete_report_name_interface(code)
