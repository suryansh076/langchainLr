from langchain_openai import ChatOpenAI
from dotenv import load_dotenv 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

template=PromptTemplate(
    template='give me 5 very important facts about topicc {topic}',
    input_variables=['topic']
)

Parser = StrOutputParser()
model= ChatOpenAI()

chain = template | model | Parser

print(chain.invoke({'topic':'embedded'}))