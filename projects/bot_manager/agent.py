from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from models import BotConfig


class BotAgent:
    def __init__(self, config: BotConfig):
        self.config = config
        self.llm = ChatOpenAI(model=config.model, streaming=True)
        self.messages = [SystemMessage(content=config.system_prompt)]

    async def stream(self, user_message: str):
        self.messages.append(HumanMessage(content=user_message))
        full_response = ""
        async for chunk in self.llm.astream(self.messages):
            token = chunk.content
            if token:
                full_response += token
                yield token
        self.messages.append(AIMessage(content=full_response))

    def reload(self, config: BotConfig):
        self.config = config
        self.llm = ChatOpenAI(model=config.model, streaming=True)
        self.messages = [SystemMessage(content=config.system_prompt)]
