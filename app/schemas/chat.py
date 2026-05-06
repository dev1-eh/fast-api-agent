"""
schemas/chat.py — 요청/응답 DTO
(Spring의 RequestDto, ResponseDto 역할)
"""

from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    model: str
