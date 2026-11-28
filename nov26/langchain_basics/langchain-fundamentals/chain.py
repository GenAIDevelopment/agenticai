from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os


load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
)


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert  {subject} instructor"
        "Teach students at the {level} level"
        "Respond in {language}"
    ),
    (
        "human",
        "Explain {topic} with a real world example"
    )
])

subject =  "physics"
level = "beginner"
language = "english"
topic = "emf"

chain = prompt | llm

response = chain.invoke({
    "subject": subject,
    "level": level,
    "language": language,
    "topic": topic
}
)

print(response.text)
