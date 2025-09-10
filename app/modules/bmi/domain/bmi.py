
from typing import Annotated
from pydantic import BaseModel, Field, ValidationError


class BodyMeasurements(BaseModel):
    weight: Annotated[float, Field(ge=0, le=200)]
    height: Annotated[float, Field(ge=0, le=3)]


def calculate_bmi(bodyMeasurements: BodyMeasurements):

    bmi = bodyMeasurements.weight / (bodyMeasurements.height ** 2)
    return bmi


if (__name__ == "__main__"):
    try:
        calculate_bmi(BodyMeasurements(weight=3000, height=100))
    except ValidationError as error:
        print(error.json())
