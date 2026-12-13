"""gen_stubs_impl —— 契约镜像同步批（shared 8546aa6..4d42191 随批）路由面占位壳。

regen 后生成区补齐 13 op（calc evaluate/record ×2、print ×3、report-name-interfaces
×8）——域实现未落地，501 NOT_IMPLEMENTED 占位先钉路由面（rails 2ad077f
GenStubsController / go 0eaee84 gen_stubs_impl / laravel c4e2f86 同波三先例，
python 家族惯用形 = impl 子类 + 组合根 router 注册）。后续业务切片落地时
逐一替换本文件对应方法——501 期间 contract-test live 若对这些 op 有断言会红
（本仓门不含 live CT，不受影响）。
"""

from __future__ import annotations

from typing import Any

from lab_management_system_fastapi.apis.calc_api_base import BaseCalcApi
from lab_management_system_fastapi.apis.print_api_base import BasePrintApi
from lab_management_system_fastapi.apis.report_name_interfaces_api_base import (
    BaseReportNameInterfacesApi,
)
from lab_management_system_fastapi.impl.errors import NotImplementedEndpointError

_STUB_MESSAGE = "endpoint not yet implemented (contract mirror sync stub)"


def _not_implemented(*_args: Any) -> None:
    """501 + {code,message} 错误信封（go notImplemented / rails not_implemented 同形）。"""
    raise NotImplementedEndpointError(_STUB_MESSAGE)


class CalcApiStub(BaseCalcApi):
    """calc 计算求值域（2 条）——占位壳。"""

    async def calc_evaluate_calc(self, calc_evaluate_request: Any) -> Any:
        _not_implemented()

    async def calc_get_calc_record(self, record_id: str) -> Any:
        _not_implemented()


class PrintApiStub(BasePrintApi):
    """print 打印模板渲染域（3 条）——占位壳。"""

    async def print_render_print(self, print_render_request: Any) -> Any:
        _not_implemented()

    async def print_list_print_templates(self) -> Any:
        _not_implemented()

    async def print_get_print_template_schema(self, code: str) -> Any:
        _not_implemented()


class ReportNameInterfacesApiStub(BaseReportNameInterfacesApi):
    """report-name-interfaces 报告名称接口域（8 条）——占位壳。"""

    async def report_name_interfaces_list_report_name_interfaces(
        self, page: int | None, page_size: int | None, keyword: str | None
    ) -> Any:
        _not_implemented()

    async def report_name_interfaces_create_report_name_interface(
        self, create_report_name_interface_request: Any
    ) -> Any:
        _not_implemented()

    async def report_name_interfaces_list_report_name_interface_links(
        self, report_name_code: str | None, interface_code: str | None
    ) -> Any:
        _not_implemented()

    async def report_name_interfaces_link_report_name_interface(
        self, report_name_interface_link: Any
    ) -> None:
        _not_implemented()

    async def report_name_interfaces_unlink_report_name_interface(
        self, report_name_interfaces_unlink_report_name_interface_request: Any
    ) -> None:
        _not_implemented()

    async def report_name_interfaces_get_report_name_interface(self, code: str) -> Any:
        _not_implemented()

    async def report_name_interfaces_update_report_name_interface(
        self, code: str, update_report_name_interface_request: Any
    ) -> Any:
        _not_implemented()

    async def report_name_interfaces_delete_report_name_interface(self, code: str) -> None:
        _not_implemented()
