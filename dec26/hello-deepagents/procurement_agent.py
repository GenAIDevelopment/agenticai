from pathlib import Path

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend

from langgraph.checkpoint.memory import InMemorySaver

from model import llm
from tools import (
    get_purchase_requirements, 
    get_vendor_quotations
)

workspace = Path("agent_workspace").resolve()

backend = FilesystemBackend(
    root_dir=str(workspace),
    virtual_mode=True
)

agent = create_deep_agent(
    model = llm,
    tools = [
        get_vendor_quotations,
        get_purchase_requirements
    ],
    skills=[
        "/skills"
    ],
    backend=backend,
    checkpointer=InMemorySaver(),
    system_prompt="""
    You are an enterprise procurment assistant

    use relavent organizational skills while performing business assignments

    Use tools to obtain actual business information

    Never invent vendor details
    """
)
