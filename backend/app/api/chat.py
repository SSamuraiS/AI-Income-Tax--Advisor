from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from pydantic import BaseModel
from app.services.llm.factory import LLMFactory

router = APIRouter(tags=["Chat"])

class ChatRequest(BaseModel):
    provider: str
    model: str
    message: str

@router.get("/config")
async def get_llm_config():
    """
    Returns available providers and their supported models.
    """
    config = {}
    for provider_name in LLMFactory.get_all_providers():
        try:
            provider = LLMFactory.get_provider(provider_name)
            config[provider_name] = await provider.get_available_models()
        except Exception as e:
            config[provider_name] = [] # specific error handling if needed
    return config

@router.post("/chat")
async def chat(req: ChatRequest):
    try:
        client = LLMFactory.get_provider(req.provider)
        reply = await client.generate(req.message, req.model)
        
        # In a real scenario, we might parse 'reply' to extract structured data 
        # (recommendations, analysis, etc.) if the LLM return format is enforced.
        # For now, we return the raw text.
        
        return {
            "provider": req.provider,
            "model": req.model,
            "reply": reply,
            # Placeholder for future structured data
            "analysis": "AI Analysis based on the input.",
            "recommendations": ["Review 80C limits", "Check HRA exemptions"] 
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
