"""
Procurement DeepAgent with a live Rich execution dashboard.

Setup:
    pip install deepagents langchain langchain-google-genai python-dotenv rich

Create a .env file beside this script:
    MODEL_PROVIDER=google_genai
    MODEL_NAME=gemini-2.5-flash
    GOOGLE_API_KEY=your_api_key

Run:
    python plan_deepagent.py
"""

import os
from typing import Any

from dotenv import load_dotenv
from rich.console import Console
from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from deepagents import create_deep_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain.agents.middleware import TodoListMiddleware
from langgraph.checkpoint.memory import InMemorySaver


console = Console()


# ---------------------------------------------------------------------
# Business tools from the notebook
# ---------------------------------------------------------------------

@tool
def get_purchase_requirements() -> dict:
    """Retrieve the organization's laptop purchase requirements.

    Returns:
        dict: Quantity, budget, warranty, delivery and selection policy.
    """
    return {
        "quantity": 10,
        "maximum_budget": 600000,
        "minimum_warranty_years": 3,
        "maximum_delivery_days": 10,
        "selection_policy": "Lowest price compliant vendor",
    }


@tool
def get_vendor_quotations() -> list[dict]:
    """Retrieve laptop purchase quotations from approved vendors.

    Returns:
        list[dict]: Vendor quotations with price, warranty and delivery.
    """
    return [
        {
            "vendor": "Vendor A",
            "total_price": 550000,
            "warranty_years": 3,
            "delivery_days": 7,
        },
        {
            "vendor": "Vendor B",
            "total_price": 510000,
            "warranty_years": 1,
            "delivery_days": 14,
        },
        {
            "vendor": "Vendor C",
            "total_price": 580000,
            "warranty_years": 3,
            "delivery_days": 5,
        },
    ]


# ---------------------------------------------------------------------
# Rich dashboard
# ---------------------------------------------------------------------

STATUS_LABELS = {
    "pending": "[dim]⏳ Pending[/dim]",
    "in_progress": "[yellow]🔄 In Progress[/yellow]",
    "completed": "[green]✅ Completed[/green]",
}


def normalize_todos(raw_todos: Any) -> list[dict[str, str]]:
    """Normalize todo state into task/status dictionaries."""
    if not isinstance(raw_todos, list):
        return []

    normalized = []
    for item in raw_todos:
        if not isinstance(item, dict):
            continue

        task = item.get("content") or item.get("task") or "Unnamed task"
        status = str(item.get("status", "pending")).lower()

        if status not in STATUS_LABELS:
            status = "pending"

        normalized.append({"task": str(task), "status": status})

    return normalized


def render_plan(todos: list[dict[str, str]], activity: str = "") -> Table:
    """Build the live execution-plan table."""
    table = Table(
        title="Procurement Agent - Execution Plan",
        expand=True,
        show_lines=True,
    )
    table.add_column("#", style="dim", width=4, justify="right")
    table.add_column("Task", style="cyan", ratio=5)
    table.add_column("Status", justify="center", ratio=2)

    if not todos:
        table.add_row("-", "Waiting for the agent to create its plan...", "[dim]Waiting[/dim]")
    else:
        for index, todo in enumerate(todos, start=1):
            table.add_row(
                str(index),
                todo["task"],
                STATUS_LABELS.get(todo["status"], "[red]Unknown[/red]"),
            )

    if activity:
        table.caption = f"Latest activity: {activity[:140]}"

    return table


def get_latest_activity(state: dict[str, Any]) -> str:
    """Get a short activity description from the latest agent state."""
    messages = state.get("messages", [])
    if not messages:
        return ""

    message = messages[-1]
    tool_calls = getattr(message, "tool_calls", None) or []

    if tool_calls:
        names = ", ".join(call.get("name", "tool") for call in tool_calls)
        return f"Calling {names}"

    content = getattr(message, "content", "")
    if isinstance(content, str) and content.strip():
        return content.strip().replace("\n", " ")

    return ""


# ---------------------------------------------------------------------
# Agent setup
# ---------------------------------------------------------------------

SYSTEM_PROMPT = """
You are an enterprise procurement analyst.

Before starting an assignment, create a structured plan using the
write_todos tool. Create the plan in a separate tool call before
invoking business tools.

Mark tasks in_progress before starting and completed after finishing.
Use the tools to retrieve actual business data. Never invent vendor data.

Evaluate every vendor against all mandatory procurement requirements.
Recommend only compliant vendors.

Use your filesystem to organize findings and prepare these reports:
- /comparision.md: vendor comparison
- /risks.md: rejected vendor details and reasons
- /recommendations.md: recommendation for management

Verify all deliverables after creating them.
Do not place purchase orders.
"""


USER_REQUEST = """
Evaluate all available laptop vendors.

1. Create a structured plan.
2. Retrieve purchase requirements.
3. Retrieve vendor quotations.
4. Evaluate vendor compliance.
5. Save a comparison in /comparision.md.
6. Save rejected vendor details in /risks.md.
7. Prepare /recommendations.md for management.
8. Verify all deliverables.

Update your todo list as work progresses.
"""


def build_agent():
    """Load configuration and create the procurement DeepAgent."""
    load_dotenv()

    provider = os.getenv("MODEL_PROVIDER")
    model_name = os.getenv("MODEL_NAME")

    if not provider or not model_name:
        raise RuntimeError(
            "MODEL_PROVIDER and MODEL_NAME must be configured in your .env file."
        )

    llm = init_chat_model(f"{provider}:{model_name}")

    agent = create_deep_agent(
        model=llm,
        tools=[
            get_purchase_requirements,
            get_vendor_quotations,
        ],
        middleware=[
            TodoListMiddleware(),
        ],
        checkpointer=InMemorySaver(),
        system_prompt=SYSTEM_PROMPT,
    )

    return agent


# ---------------------------------------------------------------------
# Run agent and update dashboard
# ---------------------------------------------------------------------

def main():
    """Run procurement analysis while displaying live todo changes."""
    try:
        agent = build_agent()
    except Exception as exc:
        console.print(f"[bold red]Agent setup failed:[/bold red] {exc}")
        raise SystemExit(1) from exc

    config = {
        "configurable": {
            "thread_id": "procurement-001",
        }
    }

    request = {
        "messages": [
            {
                "role": "user",
                "content": USER_REQUEST,
            }
        ]
    }

    latest_state: dict[str, Any] = {}
    latest_todos: list[dict[str, str]] = []

    console.print(
        Panel(
            "[bold cyan]Procurement DeepAgent[/bold cyan]\n"
            "Live execution plan and task status",
            border_style="cyan",
        )
    )

    with Live(
        render_plan(latest_todos, "Starting agent..."),
        console=console,
        refresh_per_second=4,
        screen=False,
    ) as live:
        # Values mode emits the current graph state after each step.
        for state in agent.stream(
            request,
            config=config,
            stream_mode="values",
        ):
            if not isinstance(state, dict):
                continue

            latest_state = state
            latest_todos = normalize_todos(state.get("todos", []))
            activity = get_latest_activity(state)

            live.update(render_plan(latest_todos, activity))

    # Show final state after the live stream has completed.
    latest_todos = normalize_todos(latest_state.get("todos", []))
    console.print()
    console.print(render_plan(latest_todos, "Agent execution finished"))

    messages = latest_state.get("messages", [])
    final_message = None

    for message in reversed(messages):
        if getattr(message, "type", "") == "ai":
            content = getattr(message, "content", "")
            if content:
                final_message = content
                break

    console.print()
    console.rule("[bold green]Agent Final Response[/bold green]")

    if isinstance(final_message, str):
        console.print(final_message)
    elif final_message is not None:
        console.print(final_message)
    else:
        console.print("[yellow]No final response was returned.[/yellow]")

    # DeepAgent virtual filesystem files are available in the final state.
    files = latest_state.get("files")
    if files:
        console.print()
        console.print("[bold]Files reported by the agent:[/bold]")
        for file_item in files:
            if isinstance(file_item, dict):
                console.print(f" • {file_item.get('path', file_item)}")
            else:
                console.print(f" • {file_item}")


if __name__ == "__main__":
    main()
