from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate,load_prompt

load_dotenv()

# template = PromptTemplate(template="""
# hello {Name} where do you live {Plce}
# """, input_variables =['Name','Plce']
#                           )
template = load_prompt('prompt.json')
prompt=template.invoke({
        'Name':'suryansh',
        'Plce':'lmp'
    })
model = ChatOpenAI(model='gpt-4')
print(prompt)
# print(model.invoke(prompt))