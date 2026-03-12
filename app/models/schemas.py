from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"
    model: str | None
    temperature: float = 0.7
    max_tokens: int = 10000


class ChatResponse(BaseModel):
    message: str
    session_id: str
    model: str
    usage: dict
