from openai import (
    AsyncOpenAI,
    OpenAIError,
    RateLimitError,
    AuthenticationError,
    APIConnectionError,
)
from app.core.config import settings
from app.models.schemas import ChatRequest, ChatResponse
from app.utils.logger import logger


class OpenAIService:
    def __init__(self, api_key: str = None, model: str = "", base_url: str = ""):
        self.client = AsyncOpenAI(
            api_key=api_key or settings.openai_api_key,
            base_url=base_url or settings.base_url,
        )
        self.model = model or settings.default_model

    async def chat(self, request: ChatRequest, system_prompt: str = None):
        try:
            actual_model = self.model
            logger.info(f"Send request to model {actual_model}")
            if request.model and request.model != actual_model:
                actual_model = request.model

            full_messages = request.history + [
                {"role": "user", "content": request.message}
            ]
            logger.debug(f"Full messages: {full_messages}")
            response = await self.client.chat.completions.create(
                model=actual_model,
                messages=full_messages,
                temperature=request.temperature,
                max_tokens=request.max_tokens,
            )
            logger.info(f"Received response from model {actual_model}")
            return {
                "message": response.choices[0].message.content,
                "session_id": request.session_id,
                "model": response.model,
                "usage": response.usage.model_dump(),
                "history": full_messages
                + [
                    {
                        "role": "assistant",
                        "content": response.choices[0].message.content,
                    }
                ],
            }
        except AuthenticationError:
            logger.error("Authentication error: Invalid API key")
            raise HTTPException(status_code=401, detail="Invalid API key")
        except RateLimitError:
            logger.error("Rate limit error: Exceeded API rate limit")
            raise HTTPException(status_code=429, detail="Exceeded API rate limit")
        except APIConnectionError:
            logger.error("API connection error: Failed to connect to OpenAI API")
            raise HTTPException(
                status_code=503, detail="Failed to connect to OpenAI API"
            )
        except OpenAIError as e:
            logger.error(f"OpenAI error: {str(e)}", exc_info=True)
            raise HTTPException(status_code=500, detail=f"OpenAI error: {str(e)}")
        except Exception as e:
            logger.error(f"API error: {str(e)}", exc_info=True)
            raise HTTPException(status_code=500, detail=f"API error: {str(e)}")

    async def chat_stream(self, request: ChatRequest, system_prompt: str = None):
        try:
            actual_model = self.model
            logger.info(f"Send request to model {actual_model}")
            if request.model and request.model != actual_model:
                actual_model = request.model

            full_messages = []
            if system_prompt:
                full_messages.append({"role": "system", "content": system_prompt})

            # 确保 history 是列表，并安全拼接
            history = request.history if isinstance(request.history, list) else []
            full_messages.extend(history)
            full_messages.append({"role": "user", "content": request.message})
            logger.debug(f"Full messages: {full_messages}")
            response = await self.client.chat.completions.create(
                model=actual_model,
                messages=full_messages,
                temperature=request.temperature,
                max_tokens=request.max_tokens,
                stream=True,
            )
            async for chunk in response:
                if chunk.choices and len(chunk.choices) > 0:
                    delta = chunk.choices[0].delta.content
                if delta:
                    yield delta
            logger.info(f"Received response from model {actual_model}")
        except AuthenticationError:
            yield 'data: {"error": "Invalid API Key", "code": 401}\n\n'
        except RateLimitError:
            yield 'data: {"error": "Rate limit exceeded", "code": 429}\n\n'
        except Exception as e:
            logger.error(f"Stream API error: {str(e)}", exc_info=True)
            yield 'data: {"error": "An unexpected error occurred", "code": 500}\n\n'
