import os
from fastapi import FastAPI
from dotenv import load_dotenv
import google.generativeai as genai

from app.routes import pages, chat, translate

# Load environment variables
load_dotenv()

app = FastAPI(title="Sarvam AI Gateway", description="FastAPI gateway for Sarvam AI services")

# Include routers
app.include_router(pages.router)
app.include_router(chat.router)
app.include_router(translate.router)

api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

@app.get("/models")
async def list_models_legacy():
    # In the old library, this is a function, not a client method
    models = [m.name for m in genai.list_models()]
    return {"models": models}

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)