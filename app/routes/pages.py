from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/", tags=["pages"])
async def root():
    """Health check endpoint."""
    return {"message": "Sarvam AI FastAPI is Running"}


@router.get("/chat-app", response_class=HTMLResponse, tags=["pages"])
async def chat_app(request: Request):
    """Serve the chat UI page."""
    # Define available models to be passed to the template
    models = [
        {"id": "sarvam-105b", "name": "Sarvam 105B"},
        {"id": "sarvam-30b", "name": "Sarvam 30B"},
        {"id": "gemini-2.5-flash", "name": "Gemini 2.5 Flash"},
        {"id": "gemini-1.5-pro", "name": "Gemini 1.5 Pro"},
        {"id": "compare", "name": "Compare All"},
    ]
    return templates.TemplateResponse(request, name="chat.html", context={"models": models})
