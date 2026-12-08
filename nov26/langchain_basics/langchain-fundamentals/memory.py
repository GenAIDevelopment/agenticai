from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage,
    ToolMessage
)

from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.runnables import RunnableConfig

from dotenv import load_dotenv
import os

load_dotenv()
checkpointer = InMemorySaver()
model = os.getenv('MODEL_NAME')
provider = os.getenv('MODEL_PROVIDER')

config: RunnableConfig = {"configurable": {
    "thread_id": "learning_classroom_8_dec_26_attempt_1"}}

agent = create_agent(
    f"{provider}:{model}",
    system_prompt="You are an helpful assistant",
    checkpointer=checkpointer,
)

response = agent.invoke({
    "messages": [HumanMessage(content="My name is Khaja")]
}, config=config)
print("Agent 1: Question 1")
print(response["messages"][-1].text)

response = agent.invoke({
    "messages": [HumanMessage(content="What is my name?")]
}, config=config)
print()
print()
print("Agent 1: Question 2")
print(response["messages"][-1].text)

# same config same checkpointer
agent2 = create_agent(
    f"{provider}:{model}",
    system_prompt="You are an helpful assistant",
    checkpointer=checkpointer,
)

response = agent2.invoke({
    "messages": [HumanMessage(content="What is my name?")]
}, config=config)
print()
print()
print("Agent 2: Question 2")
print(response["messages"][-1].text)


config2: RunnableConfig = {"configurable": {
    "thread_id": "learning_classroom_8_dec_26_attempt_2"}}
# same checkpointer with a different config
agent3 = create_agent(
    f"{provider}:{model}",
    system_prompt="You are an helpful assistant",
    checkpointer=checkpointer,
)

response = agent3.invoke({
    "messages": [HumanMessage(content="What is my name?")]
}, config=config2)
print()
print()
print("Agent 3: Question 2")
print(response["messages"][-1].text)


for update in agent3.stream(
    {
        "messages": [
            HumanMessage(
                content="Findout what is significance of trignometry and where is it used ?"
            )
        ]
    },
    config=config2
):
    print(update)
