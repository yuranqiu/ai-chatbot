from openai import OpenAI
from app.core.config import settings
from app.models.schemas import ChatRequest, ChatResponse


class OpenAIService:
    def __init__(self, api_key: str = None, model: str = "", base_url: str = ""):
        self.client = OpenAI(
            api_key=api_key or settings.OpenAI_API_Key,
            base_url=base_url or settings.base_url,
        )
        self.model = model or settings.default_model

    async def chat(self, request: ChatRequest):
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": request.message}],
                temperature=request.temperature,
                max_tokens=request.max_tokens,
            )
            return {
                "message": response.choices[0].message.content,
                "session_id": request.session_id,
                "model": self.model,
                "usage": response.usage.model_dump(),
            }
        except Exception as e:
            return {"error": str(e)}
