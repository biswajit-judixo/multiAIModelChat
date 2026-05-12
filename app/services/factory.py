import os
from typing import Dict, Type
from app.services.base import TranslationProvider
from app.services.sarvam_client import SarvamAPIClient
from app.services.gemini_client import GeminiAPIClient

class ProviderFactory:
    """Factory to manage and provide LLM translation providers."""
    
    _providers: Dict[str, Type[TranslationProvider]] = {
        "sarvam": SarvamAPIClient,
        "gemini": GeminiAPIClient,
    }

    @classmethod
    def get_provider(cls, provider_name: str) -> TranslationProvider:
        """Returns an instance of the requested provider."""
        provider_class = cls._providers.get(provider_name.lower())
        if not provider_class:
            raise ValueError(f"Unsupported provider: {provider_name}. Available: {list(cls._providers.keys())}")
        
        return provider_class()
