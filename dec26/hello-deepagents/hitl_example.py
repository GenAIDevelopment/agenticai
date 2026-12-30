from deepagents import create_deep_agent
from model import llm
from langgraph.checkpoint.memory import InMemorySaver


from langchain.tools import tool


@tool
def add(a: int, b: int) -> int:
    """Add two integers and return their sum.

    Args:
        a: The first integer.
        b: The second integer.

    Returns:
        The sum of the two integers.
    """
    return a + b


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers and return their product.

    Args:
        a: The first integer.
        b: The second integer.

    Returns:
        The product of the two integers.
    """
    return a * b

agent = create_deep_agent(
    model = llm,
    tools = [add, multiply],
    system_prompt="""
    You are a calculator assistant
    Always use the appropriate caclulator tool.
    Do not delegate calculations to subagents.
    Do not calculate manually.

    If a calculation is rejected do not retry
""",
    checkpointer=InMemorySaver(),
    interrupt_on={
        "add": False,
        "multiply": True
    }
)

config = {
    "configurable": {
        "thread_id": "calculator-001"
    }
}

