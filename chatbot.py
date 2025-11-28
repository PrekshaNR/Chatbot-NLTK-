from langchain_core.messages import SystemMessage,AIMessage,HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",temperature=0.7)

chatHistory=[SystemMessage(content="You are a helpful assistant")]

while True:
    user_input=input("You:")
    chatHistory.append(HumanMessage(content=user_input))
    if user_input=="exit":
        break
    result=model.invoke(chatHistory)
    chatHistory.append(AIMessage(content=result.content))
    print("AI:",result.content)
print(chatHistory)