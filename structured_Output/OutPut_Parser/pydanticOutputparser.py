from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
load_dotenv()
model= ChatOpenAI()

class person(BaseModel):
    name:str=Field(description="name of the perrson")
    age:int =Field(gt=18,description='agge of the person')
    city:str=Field(description='City of the person')

parser=PydanticOutputParser(pydantic_object=person)

template= PromptTemplate(
    template='generate he details of {place} person\n {format_inst}',
    input_variables=['place'],
    partial_variables={'format_inst':parser.get_format_instructions()}

)
prompt=template.invoke({'place':'india'})
# response=model.invoke(prompt)
# resul=parser.parse(response.content)
# resulDict=parser.parse(response.content).model_dump_json()
print(prompt)



# chain = template | model |parser 
# # print(resul)
# # print('-------------------------------')
# # print(resulDict)

# print(chain.invoke({'place':'africa'}))