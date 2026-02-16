from fastapi import APIRouter
from app.schemas.tax import TaxForm
from app.services.tax_engine import calculate_comprehensive_tax

router = APIRouter(tags=["Tax"])

@router.post("/calculate-tax")
def calculate_tax(form: TaxForm):
    return calculate_comprehensive_tax(form.dict())
