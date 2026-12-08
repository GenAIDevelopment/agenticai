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

from dotenv import load_dotenv
import os




@tool
def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        float: Sum of a and b.

    Examples:
        >>> add.invoke({"a": 10, "b": 5})
        15.0
    """
    return a + b


@tool
def sub(a: float, b: float) -> float:
    """Subtract the second number from the first number.

    Args:
        a: First number (minuend).
        b: Second number (subtrahend).

    Returns:
        float: Difference between a and b.

    Examples:
        >>> sub.invoke({"a": 10, "b": 5})
        5.0
    """
    return a - b


@tool
def mul(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        float: Product of a and b.

    Examples:
        >>> mul.invoke({"a": 10, "b": 5})
        50.0
    """
    return a * b


@tool
def divide(a: float, b: float) -> float:
    """Divide the first number by the second number.

    Args:
        a: Dividend.
        b: Divisor. Must not be zero.

    Returns:
        float: Quotient of a divided by b.

    Raises:
        ValueError: If the divisor is zero.

    Examples:
        >>> divide.invoke({"a": 10, "b": 5})
        2.0
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a / b

load_dotenv()
# Register all tools
calculator_tools = [add, sub, mul, divide]


model = os.getenv('MODEL_NAME')
provider= os.getenv('MODEL_PROVIDER')

agent = create_agent(
    f"{provider}:{model}",
    tools=calculator_tools,
    system_prompt="You are an helpful assistant with access to tools to do basic math"
)

question = input("Enter your question:  ")

response = agent.invoke(
    { 
        "messages": question
    }
)
print(response)

# 