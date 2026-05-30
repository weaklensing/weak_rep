from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.services.llm_service import llm_service

router = APIRouter(prefix="/llm", tags=["LLM"])


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        return await llm_service.chat(
            messages=request.messages,
            model=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
