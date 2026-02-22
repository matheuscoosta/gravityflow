from fastapi import APIRouter
from app.schemas.bmi_schema import BMIRequest, BMIResponse
from app.services.bmi_service import calculate_bmi

router = APIRouter()


@router.post("/bmi", response_model=BMIResponse)
def calculate_bmi_endpoint(data: BMIRequest):
    bmi, classification = calculate_bmi(data.weight, data.height)

    return BMIResponse(
        bmi=bmi,
        classification=classification
    )
