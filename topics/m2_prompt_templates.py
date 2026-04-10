from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

import dotenv

dotenv.load_dotenv()

llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are senior {language} developer. Be concise."),
    ("human", "Explain {concept} with a short code example.")
])

filled = prompt.format_messages(language="Python", concept="decorators")

# print(filled[1])

response = llm.invoke(filled)
print(response.content)