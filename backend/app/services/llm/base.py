from abc import ABC, abstractmethod

class LLMClient(ABC):

    @abstractmethod
    async def generate(self, prompt: str, model: str) -> str:
        pass
