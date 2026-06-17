from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
tem=ChatPromptTemplate([
        ('system', 'You are a helpful {domain} expert.'),
            MessagesPlaceholder(variable_name='history'),
        ('human', 'explain about {user_input} in 3 lines'),

])
chathistory=[]
with open('req.txt') as f:
    chathistory.    (f.readlines())

print(chathistory)
print('------------------')
prompt=tem.invoke({
    'domain':'AI',
    'user_input':'chatbots',
    'history':chathistory
})

print(prompt)