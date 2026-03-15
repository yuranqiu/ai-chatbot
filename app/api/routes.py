import platform, json
from fastapi import APIRouter, Depends, HTTPException, Query, Body
from fastapi.responses import StreamingResponse
from app.models.schemas import ChatRequest, ChatResponse
from app.services.openai_service import OpenAIService
from app.services.session_service import session_service
from app.utils.logger import logger
from app.services.prompt_service import prompt_service

router = APIRouter()


def get_openai_service() -> OpenAIService:
    return OpenAIService()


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


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest, service: OpenAIService = Depends(get_openai_service)
):
    logger.debug(f"Received request: {request} | session_id: {request.session_id}")
    current_history = session_service.get_history(request.session_id)
    request.history = current_history
    result = await service.chat(request)
    session_service.add_message(request.session_id, "user", request.message)
    session_service.add_message(request.session_id, "assistant", result["message"])

    return ChatResponse(
        message=result["message"],
        session_id=request.session_id,
        model=result["model"],
        usage=result["usage"],
        history=session_service.get_history(request.session_id),
    )


@router.get("/sessions/{session_id}/history")
async def get_chat_history(session_id: str):
    logger.debug(f"Request history for session_id: {session_id}")
    return session_service.get_history(session_id)


@router.get("/sessions")
async def get_sessions():
    logger.debug(f"Request list of sessions")
    return session_service.list_sessions()


@router.delete("/sessions/{session_id}")
async def delete_session(session_id: str):
    logger.debug(f"Request delete session_id: {session_id}")
    session_service.delete_session(session_id)
    return {"message": "Session deleted"}


@router.get("/prompts/roles")
async def get_roles():
    logger.debug(f"Request list of roles")
    return prompt_service.get_all_roles()


@router.get("/prompts/templates")
async def get_templates():
    logger.debug(f"Request list of templates")
    return prompt_service.get_all_templates()


@router.post("/chat/with-prompt", response_model=ChatResponse)
async def chat_with_prompt(
    request: ChatRequest,
    service: OpenAIService = Depends(get_openai_service),
    template_id: str = Query(
        None, description="提示词模板 ID (如: explain, summarize, translate)"
    ),
    template_args: dict = Body(None, description="模板变量参数 (如: {'topic': 'AI'})"),
):
    if template_id:
        if template_id not in prompt_service.get_all_templates():
            raise HTTPException(
                status_code=400,
                detail=f"Template {template_id} not found. Available templates: {prompt_service.get_all_templates()}",
            )

        formatted_message = prompt_service.format_template(
            template_id, **template_args or {}
        )
        if formatted_message:
            request.message = formatted_message
    system_prompt = prompt_service.get_role_prompt(request.role)
    history = session_service.get_history(request.session_id)
    request.history = history

    result = await service.chat(request, system_prompt=system_prompt)

    session_service.add_message(request.session_id, "user", request.message)
    session_service.add_message(request.session_id, "assistant", result["message"])

    return ChatResponse(
        message=result["message"],
        session_id=request.session_id,
        model=result["model"],
        usage=result["usage"],
        history=session_service.get_history(request.session_id),
    )


@router.post("/chat/stream")
async def chat_stream(
    request: ChatRequest, service: OpenAIService = Depends(get_openai_service)
):
    system_prompt = prompt_service.get_role_prompt(request.role)
    history = session_service.get_history(request.session_id)
    request.history = history

    async def generate_stream():
        full_response = ""
        async for delta in service.chat_stream(request, system_prompt=system_prompt):
            full_response += delta
            yield f"data: {json.dumps({'content': delta})}\n\n"
        session_service.add_message(request.session_id, "user", request.message)
        session_service.add_message(request.session_id, "assistant", full_response)
        yield f"data: DONE\n\n"

    return StreamingResponse(generate_stream(), media_type="text/event-stream")
