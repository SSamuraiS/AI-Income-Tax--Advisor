import requests
import json

try:
    response = requests.get('http://127.0.0.1:8001/api/config')
    response.raise_for_status()
    print("Config Endpoint Response:")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")
