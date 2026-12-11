"""Demonstrate the LangChain create_agent() middleware lifecycle.

Configure MODEL_PROVIDER and MODEL_NAME in your environment (or .env file).
"""

import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import (
    AgentState,
    after_agent,
    after_model,
    before_agent,
    before_model,
)
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langgraph.runtime import Runtime


@tool
def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        The sum of a and b.
    """
    return a + b


@tool
def sub(a: float, b: float) -> float:
    """Subtract the second number from the first number.

    Args:
        a: First number (minuend).
        b: Second number (subtrahend).

    Returns:
        The difference between a and b.
    """
    return a - b


@tool
def mul(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        The product of a and b.
    """
    return a * b


@tool
def divide(a: float, b: float) -> float:
    """Divide the first number by the second number.

    Args:
        a: Dividend.
        b: Divisor. Must not be zero.

    Returns:
        The quotient of a divided by b.

    Raises:
        ValueError: If the divisor is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def agent_started(state: AgentState, runtime: Runtime) -> None:
    """Run once when agent execution starts."""
    print("[AGENT] Execution started")


def model_started(state: AgentState, runtime: Runtime) -> None:
    """Run before each model call."""
    print("[MODEL] Execution started")


def agent_completed(state: AgentState, runtime: Runtime) -> None:
    """Run when agent execution completes."""
    print("[AGENT] Execution completed")


agent_with_middleware = create_agent(
    f"{provider}:{model}",
    system_prompt="You are an helpful assistant",
    tools = calculator_tools,
    middleware= [
        agent_started,
        agent_completed,
        model_started,
        model_completed
    ]
)

result = agent_with_middleware.invoke({
    "messages": [
        HumanMessage("Multiply 5 by 12 and subtract 15")
    ]
})
print(result["messages"][-1].text)