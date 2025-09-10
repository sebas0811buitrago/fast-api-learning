from typing import Annotated, Any
from fastapi import APIRouter, Query

from app.modules.bmi.domain.bmi import BodyMeasurements, calculate_bmi


router = APIRouter(tags=["bmi"], prefix="/bmi")


@router.post("/calculate")
def create_bmi_record(body_measurements: Annotated[BodyMeasurements, Query()]):

    bmi = calculate_bmi(body_measurements)

    return bmi
