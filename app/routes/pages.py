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
    return templates.TemplateResponse(request, name="chat.html", context={})
