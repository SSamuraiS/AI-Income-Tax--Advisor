
import os
from dotenv import load_dotenv

# Explicitly load .env from current directory
load_dotenv()

key = os.getenv("OPENROUTER_API_KEY")
if key:
    print(f"API Key Found: {key[:5]}...{key[-4:] if len(key) > 4 else ''}")
else:
    print("API Key NOT Found or Empty")
