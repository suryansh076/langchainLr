from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI(model='gpt-4')
while True:
    user_Input= input("You: ")
    if user_Input.lower() in ['exit','quit','goodbye']:
        print("ChatBot: Goodbye!")
        break
    response = model.invoke(user_Input)
    print(f"ChatBot: {response.content}")