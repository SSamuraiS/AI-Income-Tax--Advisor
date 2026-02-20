
import sys
import os
from fastapi.routing import APIRoute

# Add backend directory to path
sys.path.append(os.getcwd())

try:
    from app.main import app
    print("Successfully imported app.")
    
    print("\n--- Registered Routes ---")
    for route in app.routes:
        if isinstance(route, APIRoute):
            print(f"Path: {route.path} | Methods: {route.methods} | Name: {route.name}")
    print("-------------------------\n")
    
except Exception as e:
    print(f"Error importing app: {e}")
    import traceback
    traceback.print_exc()
