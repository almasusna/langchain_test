from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
import dotenv

dotenv.load_dotenv()

@tool
def get_word_count(text: str) -> int:
    """Returns number of words in a given text."""
    return len(text.split())

@tool 
def reverse_string(text: str) -> str:
    """Reverse a given string"""
    return text[::-1]

tools = [get_word_count, reverse_string]
llm = ChatOpenAI(model="gpt-4o")

agent = create_agent(llm, tools)

result = agent.invoke({
    "messages": [{"role": "user", "content":"How many words are in 'hello world foo bar'? Then reverse that phrase."}]
})

print(result["messages"])
