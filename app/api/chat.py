"""
api/chat.py — 채팅 API 엔드포인트 (Spring의 Controller 역할)

역할: 요청을 받고 → Service(Agent) 호출하고 → 응답 반환
비즈니스 로직은 여기에 두지 않음
"""

from fastapi import APIRouter

from app.agents.graph import chat
from app.logging_config import get_logger
from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter(prefix="/api/v1", tags=["chat"])

log = get_logger("api.chat")


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    채팅 API
    흐름: 요청 → Agent.chat() 호출 → 응답
    """
    log.info("chat_request", message=request.message)

    response_text = await chat(request.message)

    return ChatResponse(
        response=response_text,
        model="glm-4.5-flash",
    )
