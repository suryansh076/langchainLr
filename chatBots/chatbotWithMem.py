from langchain_openai import ChatOpenAI
from langchain.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

chat_history=[
    SystemMessage(content="You are a helpful assistant."),

]
while True:
    user_Input= input("You: ")
    if user_Input.lower() in ['exit','quit','goodbye']:
        print("ChatBot: Goodbye!")
        break
    chat_history.append(HumanMessage(content=user_Input))
    model = ChatOpenAI(model='gpt-4')
    response=model.invoke(chat_history)
    chat_history.append(AIMessage(content=response.content))
    print(f"ChatBot: {response.content}")

print(chat_history)