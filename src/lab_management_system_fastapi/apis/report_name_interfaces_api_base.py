# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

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


class BaseReportNameInterfacesApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseReportNameInterfacesApi.subclasses = BaseReportNameInterfacesApi.subclasses + (cls,)
    async def report_name_interfaces_list_report_name_interfaces(
        self,
        page: Optional[StrictInt],
        page_size: Optional[StrictInt],
        keyword: Optional[StrictStr],
    ) -> ReportNameInterfacesListReportNameInterfaces200Response:
        """分页：当前实现仅回显不切片，参照实现返回全量，无分页语义（pageSize 同）。"""
        ...


    async def report_name_interfaces_create_report_name_interface(
        self,
        create_report_name_interface_request: CreateReportNameInterfaceRequest,
    ) -> ReportNameInterface:
        ...


    async def report_name_interfaces_list_report_name_interface_links(
        self,
        report_name_code: Optional[StrictStr],
        report_name_interface_code: Optional[StrictStr],
    ) -> ReportNameInterfacesListReportNameInterfaceLinks200Response:
        ...


    async def report_name_interfaces_link_report_name_interface(
        self,
        report_name_interface_link: ReportNameInterfaceLink,
    ) -> None:
        ...


    async def report_name_interfaces_unlink_report_name_interface(
        self,
        report_name_interfaces_unlink_report_name_interface_request: ReportNameInterfacesUnlinkReportNameInterfaceRequest,
    ) -> None:
        ...


    async def report_name_interfaces_get_report_name_interface(
        self,
        code: StrictStr,
    ) -> ReportNameInterface:
        ...


    async def report_name_interfaces_update_report_name_interface(
        self,
        code: StrictStr,
        update_report_name_interface_request: UpdateReportNameInterfaceRequest,
    ) -> ReportNameInterface:
        ...


    async def report_name_interfaces_delete_report_name_interface(
        self,
        code: StrictStr,
    ) -> None:
        ...
