from pydantic import BaseModel

class ChatRequest(BaseModel):
    provider: str   # "openrouter" or "sambanova"
    model: str
    message: str
