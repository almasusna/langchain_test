from pydantic import BaseModel


class BotConfig(BaseModel):
    model: str = "gpt-4o"
    system_prompt: str = "You are a helpful assistant."


class ChatRequest(BaseModel):
    message: str
