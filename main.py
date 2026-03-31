from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate


import dotenv

dotenv.load_dotenv()

parser = JsonOutputParser()

prompt = PromptTemplate(
    template="Return a JSON object with keys 'name', 'language', and 'difficulty' for this topic: {topic}\n{format_instructions}",
    input_variables=["topic"],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)


llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

chain = prompt | llm | parser

result = chain.invoke({"topic": "LangChain agents"})
print(result)