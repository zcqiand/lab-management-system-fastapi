# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictStr
from lab_management_system_fastapi.models.calc_evaluate_request import CalcEvaluateRequest
from lab_management_system_fastapi.models.calc_evaluation_result import CalcEvaluationResult
from lab_management_system_fastapi.models.error_response import ErrorResponse


class BaseCalcApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseCalcApi.subclasses = BaseCalcApi.subclasses + (cls,)
    async def calc_evaluate_calc(
        self,
        calc_evaluate_request: CalcEvaluateRequest,
    ) -> CalcEvaluationResult:
        ...


    async def calc_get_calc_record(
        self,
        recordId: StrictStr,
    ) -> CalcEvaluationResult:
        ...
