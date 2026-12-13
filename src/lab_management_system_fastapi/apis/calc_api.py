# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from lab_management_system_fastapi.apis.calc_api_base import BaseCalcApi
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
from pydantic import StrictStr
from lab_management_system_fastapi.models.calc_evaluate_request import CalcEvaluateRequest
from lab_management_system_fastapi.models.calc_evaluation_result import CalcEvaluationResult
from lab_management_system_fastapi.models.error_response import ErrorResponse


router = APIRouter()

ns_pkg = lab_management_system_fastapi.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/api/calc/evaluate",
    responses={
        200: {"model": CalcEvaluationResult, "description": "The request has succeeded."},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["calc"],
    response_model_by_alias=True,
)
async def calc_evaluate_calc(
    calc_evaluate_request: CalcEvaluateRequest = Body(None, description=""),
) -> CalcEvaluationResult:
    if not BaseCalcApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseCalcApi.subclasses[0]().calc_evaluate_calc(calc_evaluate_request)


@router.get(
    "/api/calc/records/{recordId}",
    responses={
        200: {"model": CalcEvaluationResult, "description": "The request has succeeded."},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["calc"],
    response_model_by_alias=True,
)
async def calc_get_calc_record(
    recordId: StrictStr = Path(..., description=""),
) -> CalcEvaluationResult:
    if not BaseCalcApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseCalcApi.subclasses[0]().calc_get_calc_record(recordId)
