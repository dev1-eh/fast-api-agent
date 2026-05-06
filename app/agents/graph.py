"""
agents/graph.py — Agent 로직 (Spring의 Service 역할)

지금은 LLM 직접 호출이지만,
나중에 LangGraph 그래프로 바뀔 예정
"""

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

from app.config import settings
from app.exceptions import LLMError
from app.logging_config import get_logger

log = get_logger("agent")

# LLM 클라이언트 — 앱 전체에서 하나만 생성해서 재사용
llm = ChatOpenAI(
    model=settings.model_name,
    temperature=settings.llm_temperature,
    api_key=settings.zhipuai_api_key,
    base_url="https://open.bigmodel.cn/api/paas/v4/",
)


async def chat(message: str) -> str:
    """사용자 메시지를 받아서 LLM 응답을 반환하는 함수"""
    log.info("agent_chat", message=message)

    try:
        messages = [
            SystemMessage(content="당신은 유용한 어시스턴트입니다. 한국어로 답변하세요."),
            HumanMessage(content=message),
        ]
        ai_response = await llm.ainvoke(messages)
        return ai_response.content
    except Exception as exc:
        raise LLMError(f"LLM 호출 실패: {exc}")
