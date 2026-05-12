from pydantic import BaseModel


class TranslationRequest(BaseModel):
    text: str
    target_lang: str = "hi-IN"  # Default to Hindi
    provider: str = "sarvam"  # Default provider



class ChatRequest(BaseModel):
    text: str
    model: str = "sarvam-105b"


class ChatResponse(BaseModel):
    response: str
    reasoning_content: str | None = None


class TranslationResponse(BaseModel):
    translated_text: str
