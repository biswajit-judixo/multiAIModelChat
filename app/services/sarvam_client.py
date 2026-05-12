import os
from sarvamai import SarvamAI
from app.services.base import TranslationProvider


class SarvamAPIClient(TranslationProvider):
    def __init__(self):
        self.client = SarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))

    def translate(self, text: str, target_lang: str, source_lang: str = "en-IN") -> dict:
        """Translate text using Sarvam API."""
        try:
            response = self.client.text.translate(
                model="sarvam-translate:v1",
                input=text,
                source_language_code=source_lang,
                target_language_code=target_lang,
                speaker_gender="Male",
            )
            return {"translated_text": response}
        except Exception as e:
            raise Exception(f"Translation failed: {str(e)}")

    def chat(self, text: str, model: str = "sarvam-105b") -> dict:
        """Send chat message using Sarvam API."""
        try:
            response = self.client.chat.completions(
                model=model,
                messages=[{"role": "user", "content": text}],
                temperature=0.5,
                top_p=1,
                max_tokens=2000,
            )

            reasoning_content = None
            if hasattr(response.choices[0].message, "reasoning_content"):
                reasoning_content = response.choices[0].message.reasoning_content

            return {
                "response": response.choices[0].message.content,
                "reasoning_content": reasoning_content,
            }
        except Exception as e:
            raise Exception(f"Chat failed: {str(e)}")
