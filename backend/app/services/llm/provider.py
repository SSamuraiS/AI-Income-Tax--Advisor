from abc import ABC, abstractmethod
from typing import List, Dict, Any

class LLMProvider(ABC):
    """
    Abstract base class for LLM providers.
    Enforces a standard interface for generating text and retrieving available models.
    """

    @abstractmethod
    async def generate(self, prompt: str, model: str) -> str:
        """
        Generate a response from the LLM.
        """
        pass

    @abstractmethod
    async def get_available_models(self) -> List[Dict[str, str]]:
        """
        Return a list of available models for this provider.
        Format: [{"id": "model-id", "name": "Readable Name"}]
        """
        pass
