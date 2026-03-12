import platform
from fastapi import APIRouter
from app.models.schemas import ChatRequest, ChatResponse
from app.services.openai_service import OpenAIService

router = APIRouter()


@router.get("/")
def read_root():
    return {"message": "AI 问答机器人 v1.0", "version": "1.0.0"}


@router.get("/health")
def read_health():
    return {"status": "ok"}


@router.get("/info")
def read_info():
    return {
        "platform": platform.system(),  # 操作系统 (e.g., Linux, Windows)
        "version": platform.version(),  # 操作系统版本
        "machine": platform.machine(),  # 机器架构 (e.g., x86_64, arm64)
        "processor": platform.processor(),  # 处理器信息
        "python_version": platform.python_version(),  # Python 版本
    }


@router.post("/chat")
async def chat(request: ChatRequest):
    openai_service = OpenAIService()
    return await openai_service.chat(request)
