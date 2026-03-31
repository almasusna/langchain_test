from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
import dotenv
dotenv.load_dotenv()


llm = ChatOpenAI(model="gpt-4o")

store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

chain = RunnableWithMessageHistory(llm, get_session_history)

chain.invoke("My name is Alex.", config={"configurable": {"session_id": "dev-1"}})
response = chain.invoke("What is my name?", config={"configurable": {"session_id": "dev-1"}})
print(response.content)