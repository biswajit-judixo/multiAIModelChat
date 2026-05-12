from abc import ABC, abstractmethod
from typing import Dict, Any

class TranslationProvider(ABC):
    """Abstract base class for all translation providers."""
    
    @abstractmethod
    def translate(self, text: str, target_lang: str, source_lang: str = "en-IN") -> Dict[str, Any]:
        """Translate text to the target language."""
        pass

    @abstractmethod
    def chat(self, text: str, model: str = None) -> Dict[str, Any]:
        """Send chat message to the model."""
        pass
