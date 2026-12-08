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

from langchain_core.tools import tool

PRODUCTS = {
    "laptop": {
        "price": 55000,
        "stock": 12
    },
    "monitor": {
        "price": 15000,
        "stock": 20
    },
    "keyboard": {
        "price": 2000,
        "stock": 50
    }
}


@tool
def get_product_price(product: str) -> dict:
    """Get the current price of a product in rupees.

    Args:
        product: Product name (laptop, monitor, keyboard).

    Returns:
        dict: Product name and price in rupees.
    """
    if product not in PRODUCTS:
        return {"error": f"Product '{product}' not found"}

    return {
        "product": product,
        "price": PRODUCTS[product]["price"]
    }


@tool
def get_product_stock(product: str) -> dict:
    """Get the currently available stock of a product.

    Args:
        product: Product name (laptop, monitor, keyboard).

    Returns:
        dict: Product name and available stock quantity.
    """
    if product not in PRODUCTS:
        return {"error": f"Product '{product}' not found"}

    return {
        "product": product,
        "stock": PRODUCTS[product]["stock"]
    }



config: RunnableConfig = {"configurable": {
    "thread_id": "learning_classroom_8_dec_26_relevant_agent"}}

INSTRUCTIONS = """
You are a retail store assistant.

Always ise tools to obtain the product prices and inventory information

Never invent Product information

Use arthimetic tools for calculations

Check the store before confirming availability
Do not claim an order has been plance
"""

retail_agent = create_agent(
    f"{provider}:{model}",
    system_prompt=INSTRUCTIONS,
    checkpointer=checkpointer,
    tools=[get_product_price, get_product_stock]
)

result = retail_agent.invoke({
    "messages": [
        HumanMessage(content=""" I want 20 laptops and 30 monitors are they available and how much they 
        would cost ?
        """)
    ]
}, config=config)

print(result["messages"][-1].text)