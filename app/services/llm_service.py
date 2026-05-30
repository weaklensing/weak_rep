from openai import AsyncOpenAI
from typing import List, Dict, Any, Optional
from config.settings import settings
from app.models.schemas import ChatMessage, ChatResponse


class LLMService:
    def __init__(self):
        self._client = None
    
    @property
    def client(self):
        if self._client is None:
            self._client = AsyncOpenAI(
                api_key=settings.openai_api_key,
                base_url=settings.openai_api_base
            )
        return self._client
    
    async def chat(
        self,
        messages: List[ChatMessage],
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ) -> ChatResponse:
        model_name = model or settings.openai_model
        
        response = await self.client.chat.completions.create(
            model=model_name,
            messages=[msg.dict() for msg in messages],
            temperature=temperature,
            max_tokens=max_tokens
        )
        
        return ChatResponse(
            content=response.choices[0].message.content,
            model=response.model,
            usage=response.usage.dict() if response.usage else None
        )


llm_service = LLMService()
