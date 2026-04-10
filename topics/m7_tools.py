from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent
from langchain.agents import AgentExecutor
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

# Required prompt format for tool-calling agents
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),  # LangChain uses this to track tool calls/results internally
])

agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

result = agent_executor.invoke({
    "input": "How many words are in 'hello world foo bar'? Then reverse that phrase."
})

print(result["output"])

# llm_with_tools = llm.bind_tools(tools)

# from langchain_core.messages import HumanMessage, ToolMessage

# messages = [HumanMessage("How many words are in 'hello world foo bar'? Then reverse that phrase.")]

# # step 1 : LLM decides what tool to call
# response = llm_with_tools.invoke(messages)
# messages.append(response)

# print("Tool calls:", response.tool_calls)
# # step 2 : Execute the tools the LLM asked for 
# for tool_call in response.tool_calls:
#     if tool_call["name"] == "get_word_count":
#         result = get_word_count.invoke(tool_call["args"])
#     elif tool_call["name"] == "reverse_string":
#         result = reverse_string.invoke(tool_call["args"])

#     messages.append(ToolMessage(
#         content=str(result),
#         tool_call_id=tool_call["id"]
#     ))

# for message in messages:
#     print("Tool results:", message.content)
# # step 3: LLM sees the tool results and gives the final answer
# final = llm_with_tools.invoke(messages)
# print(final.content)
     