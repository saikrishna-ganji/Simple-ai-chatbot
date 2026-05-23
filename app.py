from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
import os
from dotenv import load_dotenv
#Load environment variables from .env file
load_dotenv()

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7)
print("Welcome to the Chatbot! Type 'exit' to quit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        print("Goodbye!")
        break

    messages = [
        SystemMessage(content="You are a helpful assistant."),
        HumanMessage(content=user_input)
    ]

    response = llm.invoke(messages)
    print(f"Bot: {response.content}\n")
