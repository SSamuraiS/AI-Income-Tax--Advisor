
import httpx
import json

url = "http://127.0.0.1:8000/api/calculate-tax"
payload = {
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

print(f"Sending POST request to {url}")
try:
    r = httpx.post(url, json=payload, timeout=5)
    print(f"Status Code: {r.status_code}")
    print(f"Response Body: {r.text}")
except Exception as e:
    print(f"Request Failed: {e}")
