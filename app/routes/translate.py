from fastapi import APIRouter, HTTPException
from app.models.schemas import TranslationRequest, TranslationResponse
from app.services.factory import ProviderFactory

router = APIRouter(prefix="/translate", tags=["translate"])

@router.post("", response_model=TranslationResponse)
async def translate_text(request: TranslationRequest):
    """Translate text to the target language using the specified provider."""
    try:
        # Get the provider instance from the factory
        provider = ProviderFactory.get_provider(request.provider)
        result = provider.translate(text=request.text, target_lang=request.target_lang)
        return result
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
