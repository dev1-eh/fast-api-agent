"""
exceptions.py — 커스텀 예외 + 글로벌 에러 핸들러
(Spring의 @ControllerAdvice 같은 역할)
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.logging_config import get_logger


# ---------- 커스텀 예외 클래스 ----------

class AppError(Exception):
    def __init__(self, message: str, error_code: str = "INTERNAL_ERROR", status_code: int = 500):
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.status_code = status_code


class LLMError(AppError):
    def __init__(self, message: str = "LLM 호출에 실패했습니다"):
        super().__init__(message=message, error_code="LLM_ERROR", status_code=502)


class NotFoundError(AppError):
    def __init__(self, message: str = "리소스를 찾을 수 없습니다"):
        super().__init__(message=message, error_code="NOT_FOUND", status_code=404)


# ---------- 글로벌 에러 핸들러 등록 ----------

def register_error_handlers(app: FastAPI):
    log = get_logger("error")

    @app.exception_handler(AppError)
    async def handle_app_error(request: Request, exc: AppError):
        log.error("app_error", error_code=exc.error_code, message=exc.message)
        return JSONResponse(
            status_code=exc.status_code,
            content={"error_code": exc.error_code, "message": exc.message},
        )

    @app.exception_handler(Exception)
    async def handle_unexpected_error(request: Request, exc: Exception):
        log.error("unexpected_error", error=str(exc))
        return JSONResponse(
            status_code=500,
            content={"error_code": "INTERNAL_ERROR", "message": "서버 내부 오류"},
        )
