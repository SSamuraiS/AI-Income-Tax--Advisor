from app.services.llm.provider import LLMProvider
from app.services.llm.openrouter import OpenRouterClient
from app.services.llm.sambanova import SambaNovaClient

class LLMFactory:
    """
    Factory class to get the appropriate LLM provider instance.
    """

    @staticmethod
    def get_provider(provider_name: str) -> LLMProvider:
        if provider_name.lower() == "openrouter":
            return OpenRouterClient()
        elif provider_name.lower() == "sambanova":
            return SambaNovaClient()
        else:
            raise ValueError(f"Unknown provider: {provider_name}")

    @staticmethod
    def get_all_providers() -> list[str]:
        return ["openrouter", "sambanova"]
