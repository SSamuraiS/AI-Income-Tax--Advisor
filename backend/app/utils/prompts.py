def tax_advice_prompt(tax_data, tax_result):
    return f"""
You are an Indian income tax advisor.

User details:
Annual Income: {tax_data['annual_income']}
Age: {tax_data['age']}

Calculated Tax:
Taxable Income: {tax_result['taxable_income']}
Tax Payable: {tax_result['tax_payable']}

Suggest legal tax-saving options and explain simply.
"""
