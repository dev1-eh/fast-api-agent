"""
main.py — FastAPI 앱 설정 (Spring의 Application.java 역할)

이 파일은 "설정"만 합니다:
- 미들웨어 등록
- 에러 핸들러 등록
- 라우터 연결
"""

from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import FastAPI, Request

from app.logging_config import setup_logging, get_logger
from app.exceptions import register_error_handlers
from app.api.chat import router as chat_router


# ---------- 미들웨어 ----------

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        log = get_logger("api")
        log.info("request_started", method=request.method, path=request.url.path)
        response = await call_next(request)
        log.info("request_finished", method=request.method, path=request.url.path, status=response.status_code)
        return response


# ---------- 앱 생성 ----------

app = FastAPI(title="AI Agent API", version="0.1.0")

setup_logging()
app.add_middleware(LoggingMiddleware)
register_error_handlers(app)

# 라우터 연결 (Controller 등록)
app.include_router(chat_router)


@app.get("/")
def root():
    return {"message": "AI Agent API 서버가 실행 중입니다"}


@app.get("/health")
def health():
    return {"status": "ok"}
