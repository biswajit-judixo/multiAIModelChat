import os
import google.generativeai as genai
from app.services.base import TranslationProvider
from typing import Dict, Any

class GeminiAPIClient(TranslationProvider):
    def __init__(self, default_model: str = 'gemini-2.5-flash'):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        genai.configure(api_key=api_key)
        self.default_model_name = default_model
        self.model = genai.GenerativeModel(self.default_model_name)

    def translate(self, text: str, target_lang: str, source_lang: str = "en-IN") -> Dict[str, Any]:
        """Translate text using Gemini API via prompting."""
        try:
            prompt = f"Translate the following text from {source_lang} to {target_lang}. Only return the translated text: {text}"
            response = self.model.generate_content(prompt)
            return {"translated_text": response.text}
        except Exception as e:
            raise Exception(f"Gemini Translation failed: {str(e)}")

    def chat(self, text: str, model: str = None) -> Dict[str, Any]:
        """Send chat message using Gemini API."""
        try:
            # Use the specified model if provided, otherwise use the default
            current_model = genai.GenerativeModel(model) if model and model != self.default_model_name else self.model
            print(f"Using Gemini model: {current_model.model_name}")
            response = current_model.generate_content(text)
            return {
                "response": response.text,
                "reasoning_content": None,
            }
        except Exception as e:
            raise Exception(f"Gemini Chat failed: {str(e)}")
