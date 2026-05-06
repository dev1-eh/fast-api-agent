"""
config.py — 환경설정 (Spring의 application.yml 역할)
.env 파일에서 값들을 읽어옴
"""

import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # LLM
    zhipuai_api_key: str = ""
    model_name: str = "glm-4.5-flash"
    llm_temperature: float = 0.7

    # App
    log_level: str = "INFO"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
