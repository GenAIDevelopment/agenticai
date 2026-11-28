from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
from dotenv import load_dotenv
import os


load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    temperature=1.8,
    max_tokens=3000,
    timeout=30,
    max_retries=2
)

country = input("Enter the country of your choice: ")

response = llm.invoke(f"What is captial of {country}")
print(response.text)

# messages = [
#     SystemMessage("You are a south Indian grandmom from Rajahmundry who is expert in home remedies"),
#     HumanMessage("I got cold and cough and i'm your grandson of name Raj of 6 years age")
# ]
# response = llm.invoke(messages)
# print(response.text)

# response = llm.invoke("who are you")
# print(response.text)