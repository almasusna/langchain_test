from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import create_agent
from prompts import get_system_prompt
from tools import appointment_tools
from langchain_core.messages import HumanMessage
import dotenv

dotenv.load_dotenv()

llm = ChatOpenAI(model="gpt-4o")


prompt = ChatPromptTemplate.from_messages([
    ("system", get_system_prompt()),
    MessagesPlaceholder(variable_name="chat_history", optional=True),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad")
])

agent = create_agent(model=llm, tools=appointment_tools, system_prompt=get_system_prompt())

# result = agent.invoke({
#     "messages": [{"role": "user", "content": "Schedule me a haircut appointment for tomorrow at 2pm"}]
# })

# print(result["messages"][-1].content)

userMessage = ""
messages = []
while userMessage != "exit":
    userMessage = input("Me: ")
    if userMessage == "exit":
        break

    messages.append(HumanMessage(content=userMessage))

    result = agent.invoke({"messages": messages})
    messages = result["messages"]
    print("Agent: ", result["messages"][-1].content)
