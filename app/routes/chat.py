from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.services.factory import ProviderFactory
import asyncio
from typing import List, Dict, Any

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Standard chat endpoint for a single model."""
    try:
        # Map the model name to a provider.
        provider_name = "sarvam" if "sarvam" in request.model.lower() else "gemini"
        provider = ProviderFactory.get_provider(provider_name)
        result = provider.chat(text=request.text, model=request.model)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/compare")
async def compare_chat(request: ChatRequest):
    """Compare responses from all available providers."""
    try:
        # Define providers to compare
        providers_to_use = ["sarvam", "gemini"]
        
        async def get_response(p_name):
            try:
                provider = ProviderFactory.get_provider(p_name)
                # Run the synchronous chat method in a thread to avoid blocking
                return p_name, await asyncio.to_thread(provider.chat, text=request.text)
            except Exception as e:
                return p_name, {"response": f"Error: {str(e)}", "reasoning_content": None}

        # Execute all requests in parallel
        tasks = [get_response(p) for p in providers_to_use]
        results = await asyncio.gather(*tasks)
        
        # Convert list of tuples to a dictionary
        return {p_name: res for p_name, res in results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
