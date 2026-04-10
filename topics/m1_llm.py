from langchain_openai import ChatOpenAI
import dotenv
import json

dotenv.load_dotenv()

llm = ChatOpenAI(model="gpt-4o")
response = llm.invoke("What is vector database?")
print(response.content)