
import sys
import os

# Add backend directory to path so we can import app modules
sys.path.append(os.getcwd())

try:
    from app.schemas.tax import TaxForm
    from app.services.tax_engine import calculate_comprehensive_tax
    
    print("Successfully imported modules.")

    # Sample data mimicking Frontend request
    test_data = {
        "age": 30,
        "annual_income": 1500000,
        "income_from_interest": 10000,
        "income_from_other_sources": 5000,
        "hra_received": 200000,
        "rent_paid": 240000,
        "state": "Delhi",
        "city_type": "Metro",
        "section_80c": 150000,
        "section_80d": 25000,
        "section_80ccd_1b": 50000,
        "section_80tta": 10000,
        "home_loan_interest": 0,
        "preferred_regime": "Auto"
    }
    
    print(f"Testing with data: {test_data}")
    
    # Validation step (simulate FastAPI)
    form = TaxForm(**test_data)
    print("Schema Validation Passed.")
    
    # Calculation step
    result = calculate_comprehensive_tax(form.dict())
    print("Calculation Successful.")
    print("Result Old Regime Tax:", result["old_regime"]["total_tax_payable"])
    print("Result New Regime Tax:", result["new_regime"]["total_tax_payable"])
    print("Best Regime:", result["best_regime"])
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
