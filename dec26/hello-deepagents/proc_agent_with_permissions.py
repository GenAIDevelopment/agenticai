from deepagents import (
    FilesystemPermission,
    create_deep_agent
)

from pathlib import Path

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
    model=llm,
    tools=[
        get_vendor_quotations,
        get_purchase_requirements
    ],
    skills=[
        "/skills"
    ],
    backend=backend,
    permissions=[
        FilesystemPermission(
            operations=["read", "write"],
            paths=["/confidential/**"],
            mode="deny"
        ),

        FilesystemPermission(
            operations=["write"],
            paths=["/reports/**"],
            mode="allow"
        ),

        FilesystemPermission(
            operations=["write"],
            paths=["/**"],
            mode="deny"
        )

    ],
    checkpointer=InMemorySaver(),
    system_prompt="""
        You are an enterprise procurment assistant
    
        use relavent organizational skills while performing business assignments
    
        Use tools to obtain actual business information
    
        Never invent vendor details
        """
)

config = {
    "configurable": {
        "thread_id": "permissons-demo-001"
    }
}

while True:
    query = input("\nYou: ")
    if query.lower() == "exit":
        break

    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": query
            }
        ]
    }, config=config)

    for message in result["messages"]:
        message.pretty_print()