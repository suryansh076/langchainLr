from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate, HumanMessagePromptTemplate
from dotenv import load_dotenv

load_dotenv()

tem=ChatPromptTemplate([
    
        ('system', 'You are a helpful {domain} expert.'),
        ('human', 'explain about {user_input} in 3 lines')
    
])

prompt=tem.invoke({
    'domain':'AI',
    'user_input':'chatbots'
})

print(prompt)
# model = ChatOpenAI(model='gpt-4')

# print(model.invoke(prompt).content)