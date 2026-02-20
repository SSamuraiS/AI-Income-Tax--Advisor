def get_professional_tax(state: str, gross_income: float) -> float:
    """
    Returns annual Professional Tax based on State and Gross Income.
    Simplified slab roughly matching FY 24-25.
    """
    state = state.lower()
    
    # States with PT approx ₹2500/year (₹200/mo * 11 + ₹300 or similar)
    high_pt_states = ["maharashtra", "karnataka", "telangana", "andhra pradesh", "west bengal", "tamil nadu", "gujarat", "madhya pradesh", "kerala", "odisha"]
    
    if state in high_pt_states:
        if gross_income > 150000: # Rough lower limit
            return 2500
        elif gross_income > 100000: 
            return 2000 # Approx
        else:
            return 0
            
    # States with lower or specific rules (simplified for now to 0 or 2500 split)
    # North Indian states mostly 0 (Delhi, Haryana, UP, Punjab, Rajasthan)
    
    return 0

def calculate_tax_old_regime(data: dict):
    # Extract values with defaults
    salary = data.get("annual_income", 0)
    interest = data.get("income_from_interest", 0)
    other = data.get("income_from_other_sources", 0)
    gross_income = salary + interest + other

    # Professional Tax
    prof_tax = get_professional_tax(data.get("state", "Delhi"), gross_income)

    # Deductions
    ded_80c = min(data.get("section_80c", 0), 150000)
    ded_80d = min(data.get("section_80d", 0), 25000) # Basic limit, could be 50k for seniors
    ded_80ccd_1b = min(data.get("section_80ccd_1b", 0), 50000)
    ded_80tta = min(data.get("section_80tta", 0), 10000)
    home_loan_interest = min(data.get("home_loan_interest", 0), 200000)
    
    # Standard Deduction (Old Regime)
    std_deduction = 50000 
    
    # HRA Calculation (Simplistic)
    hra_exemption = 0
    if data.get("hra_received", 0) > 0 and data.get("rent_paid", 0) > 0:
        actual_hra = data.get("hra_received", 0)
        rent_minus_10_percent = max(0, data.get("rent_paid", 0) - (0.10 * salary))
        
        # Use city_type if available, fallback to metro_city bool
        is_metro = data.get("city_type", "Non-Metro") == "Metro" or data.get("metro_city", False)
        limit_percent = 0.50 if is_metro else 0.40
        
        hra_limit = limit_percent * salary
        hra_exemption = min(actual_hra, rent_minus_10_percent, hra_limit)

    total_deductions = std_deduction + prof_tax + ded_80c + ded_80d + ded_80ccd_1b + ded_80tta + home_loan_interest + hra_exemption
    taxable_income = max(0, gross_income - total_deductions)

    # Old Regime Slabs (FY 24-25 / AY 25-26 - Slabs same for <60 age)
    # 0-2.5L: Nil, 2.5-5L: 5%, 5-10L: 20%, >10L: 30%
    base_tax = 0
    if taxable_income <= 250000:
        base_tax = 0
    elif taxable_income <= 500000:
        base_tax = (taxable_income - 250000) * 0.05
    elif taxable_income <= 1000000:
        base_tax = 12500 + (taxable_income - 500000) * 0.20
    else:
        base_tax = 112500 + (taxable_income - 1000000) * 0.30

    # Rebate u/s 87A (limit 5L taxable income -> 12.5k tax)
    if taxable_income <= 500000:
        base_tax = 0

    cess = base_tax * 0.04
    total_tax = base_tax + cess

    return {
        "regime": "Old Regime",
        "gross_income": gross_income,
        "total_deductions": total_deductions,
        "taxable_income": taxable_income,
        "base_tax": round(base_tax, 2),
        "cess": round(cess, 2),
        "total_tax_payable": round(total_tax, 2),
        "components": {
            "Standard Deduction": std_deduction,
            "80C": ded_80c,
            "80D": ded_80d,
            "80CCD(1B) (NPS)": ded_80ccd_1b,
            "HRA Exemption": round(hra_exemption, 2),
            "Home Loan Interest": home_loan_interest
        }
    }

def calculate_tax_new_regime(data):
    # New Regime (FY 24-25)
    salary = data.get("annual_income", 0)
    interest_income = data.get("income_from_interest", 0)
    other_income = data.get("income_from_other_sources", 0)
    gross_income = salary + interest_income + other_income
    
    # Standard Deduction (New Regime increased logic)
    # In interim budget 2024, no change, still 50k. 
    # But let's assume standard logic: 50k for salaried.
    # Note: Effectively standard deduction applies to both now for salaried.
    std_deduction = 50000 
    
    # New regime allows very few deductions (like employer NPS 80CCD(2) - not in our form yet).
    # Assuming standard deduction is the main one.
    # Standard Deduction applies only to Salary income
    # Ensure we don't deduct more than the salary itself (though practically std dev is flat 50k for salaried)
    # If salary is 0, std deduction should be 0.
    if salary > 0:
        std_deduction = 50000
    else:
        std_deduction = 0

    total_deductions = std_deduction
    taxable_income = max(0, gross_income - total_deductions)
    
    # New Regime Slabs (FY 23-24 onwards default)
    # 0-3L: Nil
    # 3-6L: 5%
    # 6-9L: 10%
    # 9-12L: 15%
    # 12-15L: 20%
    # >15L: 30%
    
    base_tax = 0
    if taxable_income <= 300000:
        base_tax = 0
    elif taxable_income <= 600000:
        base_tax = (taxable_income - 300000) * 0.05
    elif taxable_income <= 900000:
        base_tax = 15000 + (taxable_income - 600000) * 0.10
    elif taxable_income <= 1200000:
        base_tax = 45000 + (taxable_income - 900000) * 0.15
    elif taxable_income <= 1500000:
        base_tax = 90000 + (taxable_income - 1200000) * 0.20
    else:
        # 0-3L: 0
        # 3-6L: 5% of 3L = 15k
        # 6-9L: 10% of 3L = 30k (cum 45k)
        # 9-12L: 15% of 3L = 45k (cum 90k)
        # 12-15L: 20% of 3L = 60k (cum 150k)
        base_tax = 150000 + (taxable_income - 1500000) * 0.30
        
    # Rebate u/s 87A (limit 7L taxable income -> 25k tax)
    if taxable_income <= 700000:
        base_tax = 0
        
    cess = base_tax * 0.04
    total_tax = base_tax + cess
    
    return {
        "regime": "New Regime",
        "gross_income": gross_income,
        "total_deductions": total_deductions,
        "taxable_income": taxable_income,
        "base_tax": round(base_tax, 2),
        "cess": round(cess, 2),
        "total_tax_payable": round(total_tax, 2)
    }

def calculate_comprehensive_tax(data):
    old_regime = calculate_tax_old_regime(data)
    new_regime = calculate_tax_new_regime(data)
    
    # Determine formatted breakdown for Chart (using the better regime typically, or Old for detail)
    # Let's show Old Regime breakdown by default as it has more "parts" (deductions)
    # But the "Net Income" view should be based on the LOWER tax.
    
    best_regime = "New Regime" if new_regime["total_tax_payable"] < old_regime["total_tax_payable"] else "Old Regime"
    tax_saved = abs(old_regime["total_tax_payable"] - new_regime["total_tax_payable"])
    
    # Optimization Suggestions
    suggestions = []
    if data.get("section_80c", 0) < 150000:
        gap = 150000 - data.get("section_80c", 0)
        suggestions.append(f"Invest ₹{gap:,} more in 80C (PPF, ELSS, LIC) to save tax.")
    
    if data.get("section_80ccd_1b", 0) < 50000:
         gap = 50000 - data.get("section_80ccd_1b", 0)
         suggestions.append(f"Invest ₹{gap:,} in NPS (80CCD 1B) for extra deduction.")
         
    if data.get("section_80d", 0) == 0:
        suggestions.append("Consider Health Insurance (80D) for yourself and parents.")

    # Chart Breakdown (Dynamic based on selected regime in frontend, but here we provide a default)
    # We will provide "Comparison" data.
    
    return {
        "old_regime": old_regime,
        "new_regime": new_regime,
        "best_regime": best_regime,
        "tax_saved": round(tax_saved, 2),
        "suggestions": suggestions,
        # Backward compatibility for existing chart (using Old Regime logic for detailed view)
        "breakdown": [
            {"name": "Net Income", "value": round(old_regime["gross_income"] - old_regime["total_tax_payable"], 2)},
            {"name": "Tax", "value": round(old_regime["total_tax_payable"], 2)},
            {"name": "Deductions", "value": round(old_regime["total_deductions"], 2)},
        ]
    }
