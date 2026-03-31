from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import dotenv

dotenv.load_dotenv()

llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are senior {language} developer. Be concise."),
    ("human", "Explain {concept} with a short code example.")
])

chain = prompt | llm | StrOutputParser()
result = chain.invoke({"language": "Python", "concept": "decorators"})
print(result)