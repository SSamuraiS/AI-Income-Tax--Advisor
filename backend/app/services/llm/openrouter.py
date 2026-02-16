import httpx
from typing import List, Dict, Any
from app.services.llm.provider import LLMProvider
from app.config import settings

class OpenRouterClient(LLMProvider):

    async def get_available_models(self) -> List[Dict[str, str]]:
        """
        Fetches available models dynamically from OpenRouter.
        """
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get("https://openrouter.ai/api/v1/models")
                response.raise_for_status()
                data = response.json().get("data", [])
                
                models = []
                for model in data:
                    # Filter for free models or just list all? user said "models present in original site"
                    # Showing all might be too many (hundreds). Let's filter for 'free' or just show 'free' ones for now 
                    # as user context was about free models errors. 
                    # Actually, seeing the user request, they want "models present in original site" 
                    # "listed under the openrouter... options"
                    # "then we will have the list of those models... that are working"
                    
                    # OpenRouter returns a huge list. Let's just return them all but maybe sorted?
                    # Or limit to somewhat reasonable ones.
                    # For a tax advisor, maybe we just return everything and let the user search/select.
                    # But the UI is a dropdown.
                    
                    # To be safe and useful, I will prioritize and maybe label them.
                    # For now, let's map ALL of them.
                    models.append({
                        "id": model["id"],
                        "name": model["name"]
                    })
                
                # Sort by name
                models.sort(key=lambda x: x["name"])
                return models
        except Exception as e:
            print(f"Error fetching OpenRouter models: {e}")
            # Fallback to a small static list if API fails
            return [
                {"id": "google/gemini-2.0-flash-lite-preview-02-05:free", "name": "Gemini 2.0 Flash Lite (Free)"},
                {"id": "meta-llama/llama-3-8b-instruct:free", "name": "Llama 3 8B (Free)"},
            ]

    async def generate(self, prompt: str, model: str) -> str:
        headers = {
            "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://taxadvisor.ai", # Required by OpenRouter
            "X-Title": "AI Tax Advisor"
        }

        payload = {
            "model": model,
            "messages": [{"role": "user", "content": prompt}]
        }

        async with httpx.AsyncClient(timeout=60) as client:
            try:
                response = await client.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers=headers,
                    json=payload
                )
                response.raise_for_status()
                return response.json()["choices"][0]["message"]["content"]
            except httpx.HTTPStatusError as e:
                # Log error here in a real app
                return f"Error from OpenRouter: {e.response.text}"
            except Exception as e:
                return f"An error occurred: {str(e)}"
