# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictBytes, StrictStr
from typing import List, Tuple, Union
from lab_management_system_fastapi.models.print_field_schema_mismatch_error import PrintFieldSchemaMismatchError
from lab_management_system_fastapi.models.print_forbidden_error import PrintForbiddenError
from lab_management_system_fastapi.models.print_render_request import PrintRenderRequest
from lab_management_system_fastapi.models.print_template_manifest_item import PrintTemplateManifestItem
from lab_management_system_fastapi.models.print_template_not_found_error import PrintTemplateNotFoundError
from lab_management_system_fastapi.models.print_template_schema import PrintTemplateSchema
from lab_management_system_fastapi.models.print_unauthorized_error import PrintUnauthorizedError


class BasePrintApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BasePrintApi.subclasses = BasePrintApi.subclasses + (cls,)
    async def print_render_print(
        self,
        print_render_request: PrintRenderRequest,
    ) -> bytes:
        ...


    async def print_list_print_templates(
        self,
    ) -> List[PrintTemplateManifestItem]:
        ...


    async def print_get_print_template_schema(
        self,
        code: StrictStr,
    ) -> PrintTemplateSchema:
        ...
