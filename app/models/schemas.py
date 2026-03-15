from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        ..., description="用户消息", json_schema_extra={"example": "你好"}
    )
    session_id: str = Field("default", description="会话ID")
    model: str | None = Field(
        None,
        description="模型名称,如果为空则使用默认模型",
        json_schema_extra={"example": ""},
    )
    role: str = Field(
        "assistant", description="角色 ID (如 coder, teacher, translator)"
    )
    history: list[dict] = Field([], description="消息历史记录")
    temperature: float = Field(0.7, description="温度参数,控制输出的随机性")
    max_tokens: int = Field(10000, description="最大令牌数,控制输出的长度")


class ChatResponse(BaseModel):
    message: str = Field(
        ...,
        description="模型回复消息",
        json_schema_extra={"example": "你好！有什么我可以帮助你的吗？"},
    )
    session_id: str = Field("default", description="会话ID")
    model: str = Field(..., description="模型名称", json_schema_extra={"example": ""})
    history: list[dict] = Field([], description="消息历史记录")
    usage: dict = Field({}, description="API使用统计")
