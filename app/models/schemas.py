from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        description="用户消息",
        max_length=1000,
        json_schema_extra={"example": "你好"},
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
    temperature: float = Field(
        0.7,
        description="温度参数,控制输出的随机性",
        ge=0,  # 最小值 0
        le=2.0,  # 最大值 2
    )
    max_tokens: int = Field(
        1000,
        description="最大令牌数,控制输出的长度",
        ge=1,  # 最小值 1
        le=4096,  # 最大值 4096
    )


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


class ErrorResponse(BaseModel):
    error: str = Field(..., description="错误信息")
    detail: str | None = Field(None, description="错误详情")
    code: int | None = Field(None, description="错误码")
