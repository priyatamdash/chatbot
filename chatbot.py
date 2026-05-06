from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage,SystemMessage,HumanMessage
model = ChatMistralAI(model="mistral-small-2603",temperature=0.9,max_tokens=30)
print("chosse your Ai mode")
print("press 1 for angry modee")
print("press 2 for funny mode")
print("press 3 for sad mode")
choice = int(input("tell your response:-"))
if choice==1:
    mode="Ypur are an angry Ai agent. Your respond aggeressicely and impatiently."
elif choice==2:
    mode="You are a very funny AI agent. You respond with humor and jokes."
elif choice==3:
    mode = "You are a very sad AI agent. You respond in a depressed and emotional tone."


messag=[
    SystemMessage(content=mode)

]
while True:
    print("enter 0 for exit")   
    prompt = input("You : ")
    messag.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    response = model.invoke(messag)
    messag.append(AIMessage(content=response.content))
    print("Bot :",response.content)
print(messag)