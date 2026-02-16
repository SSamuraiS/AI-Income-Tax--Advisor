import httpx
from typing import List, Dict, Any
from app.services.llm.provider import LLMProvider
from app.config import settings

class SambaNovaClient(LLMProvider):

    async def get_available_models(self) -> List[Dict[str, str]]:
        """
        Fetches available models dynamically from SambaNova.
        """
        headers = {
            "Authorization": f"Bearer {settings.SAMBANOVA_API_KEY}",
            "Content-Type": "application/json"
        }
        
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                # SambaNova is OpenAI compatible, so /v1/models should work
                response = await client.get("https://api.sambanova.ai/v1/models", headers=headers)
                response.raise_for_status()
                data = response.json().get("data", [])
                
                models = []
                for model in data:
                    models.append({
                        "id": model["id"],
                        "name": model["id"]  # SambaNova usually uses ID as name
                    })
                
                # Sort by name
                models.sort(key=lambda x: x["name"])
                return models

        except Exception as e:
            print(f"Error fetching SambaNova models: {e}")
            # Fallback to hardcoded list if API fails
            return [
                {"id": "Meta-Llama-3.1-8B-Instruct", "name": "Llama 3.1 8B"},
                {"id": "Meta-Llama-3.1-70B-Instruct", "name": "Llama 3.1 70B"},
                {"id": "Meta-Llama-3.1-405B-Instruct", "name": "Llama 3.1 405B"},
            ]

    async def generate(self, prompt: str, model: str) -> str:
        headers = {
            "Authorization": f"Bearer {settings.SAMBANOVA_API_KEY}",
            "Content-Type": "application/json"
        }

        # SambaNova often uses OpenAI-compatible payload structure now, but let's stick to their specific if known.
        # However, many implementations use the standard chat/completion format.
        # Providing a standard payload.
        
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": "You are a helpful Indian Income Tax Assistant."},
                {"role": "user", "content": prompt}
            ]
        }

        async with httpx.AsyncClient(timeout=60) as client:
             try:
                # SambaNova Fast API endpoint (OpenAI compatible)
                response = await client.post(
                    "https://api.sambanova.ai/v1/chat/completions", 
                    headers=headers,
                    json=payload
                )
                response.raise_for_status()
                return response.json()["choices"][0]["message"]["content"]
             except httpx.HTTPStatusError as e:
                return f"Error from SambaNova: {e.response.text}"
             except Exception as e:
                return f"An error occurred: {str(e)}"
