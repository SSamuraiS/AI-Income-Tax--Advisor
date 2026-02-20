from pydantic import BaseModel

class TaxForm(BaseModel):
    age: int = 30
    annual_income: float
    
    # Detailed Income Sources (Optional)
    income_from_interest: float = 0
    income_from_other_sources: float = 0
    
    # Deductions
    section_80c: float = 150000
    section_80d: float = 25000
    section_80ccd_1b: float = 0  # NPS (Max 50k)
    section_80tta: float = 0     # Savings Interest (Max 10k)
    home_loan_interest: float = 0 # Sec 24 (Max 2L)
    
    # Location / Metadata
    metro_city: bool = False # Deprecated in favor of city_type logic, but kept for compatibility
    city_type: str = "Non-Metro" # "Metro" or "Non-Metro"
    state: str = "Delhi" # Default state
    # Additional HRA fields
    hra_received: float = 0
    rent_paid: float = 0
    preferred_regime: str = "Auto" # "Auto", "Old", "New"


