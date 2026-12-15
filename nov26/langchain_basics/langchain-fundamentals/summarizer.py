"""Test LangChain agent conversation summarization.

Create a .env file with:
    MODEL_PROVIDER=google_genai
    MODEL_NAME=gemini-2.5-flash

Install:
    pip install -U langchain langgraph langchain-google-genai python-dotenv

Run:
    python summarizer.py

The script reports whether earlier messages disappeared from the persisted
conversation state after each turn. This is a practical signal that the
summarization middleware compacted the conversation.
"""

from __future__ import annotations

import os
from typing import Any

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import PIIMiddleware, SummarizationMiddleware
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.checkpoint.memory import InMemorySaver


SUMMARY_TRIGGER_TOKENS = 2000
MESSAGES_TO_KEEP = 6
THREAD_ID = "summarizer-test"

TEST_QUESTIONS = [
    "Whats the best way to pay loan quickly",
    "Lets take an example of loan of 15 lakhs with intrest 9.0 %",
    "can you simplify",
    "i didn't understand",
    "sounds intresting",
    "Explain how the EMI is calculated for this loan, including the formula and each variable.",
    "Show me the monthly EMI for a 15 lakh loan at 9 percent interest for 5 years.",
    "What happens to the EMI if I choose a 7 year tenure instead of 5 years?",
    "Compare the total interest paid over 5, 7, and 10 years.",
    "Explain the difference between reducing the EMI and reducing the loan tenure.",
    "Suppose I receive a yearly bonus of 1 lakh. Should I use it to make a loan prepayment?",
    "Explain how making an extra payment every month affects the outstanding principal.",
    "What is an amortization schedule? Show how the principal and interest portions change over time.",
    "Are there any charges or conditions I should check before making a part-prepayment?",
    "Explain fixed interest rates versus floating interest rates in simple terms.",
    "If the interest rate increases from 9 percent to 10 percent, what could happen to my EMI?",
    "Give me a practical repayment strategy if I can pay 5,000 rupees extra every month.",
    "What emergency savings should I keep before using all my extra money for loan repayment?",
    "Summarize the repayment options we discussed and recommend what information I should compare before deciding.",
    "Now explain the entire strategy again as if I am a beginner, using a simple numerical example.",
]


def get_token_usage(response: dict[str, Any]) -> dict[str, int]:
    """Return token usage reported by AI messages in this response state."""
    totals = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0}

    for message in response.get("messages", []):
        if isinstance(message, AIMessage) and message.usage_metadata:
            totals["input_tokens"] += message.usage_metadata.get("input_tokens", 0)
            totals["output_tokens"] += message.usage_metadata.get("output_tokens", 0)
            totals["total_tokens"] += message.usage_metadata.get("total_tokens", 0)

    return totals


def message_ids(messages: list[Any]) -> set[str]:
    """Collect IDs for messages that have an ID."""
    return {
        message.id
        for message in messages
        if getattr(message, "id", None) is not None
    }


def build_summarizing_agent():
    """Build the agent with PII and conversation summarization middleware."""
    load_dotenv()

    provider = os.getenv("MODEL_PROVIDER")
    model = os.getenv("MODEL_NAME")

    if not provider or not model:
        raise EnvironmentError(
            "Set MODEL_PROVIDER and MODEL_NAME in your .env file."
        )

    model_name = f"{provider}:{model}"

    return create_agent(
        model=model_name,
        tools=[],
        system_prompt="You are a financial assistant",
        middleware=[
            PIIMiddleware(
                "email",
                strategy="redact",
                apply_to_input=True,
            ),
            PIIMiddleware(
                "credit_card",
                strategy="mask",
                apply_to_input=True,
            ),
            SummarizationMiddleware(
                model=model_name,
                trigger=("tokens", SUMMARY_TRIGGER_TOKENS),
                keep=("messages", MESSAGES_TO_KEEP),
            ),
        ],
        checkpointer=InMemorySaver(),
    )


def ask_question(
    question: str,
    agent: Any,
    thread_id: str = THREAD_ID,
) -> tuple[dict[str, Any], bool, int, int]:
    """Invoke the agent and detect whether prior messages were removed.

    The comparison uses the checkpointed state before and after this turn.
    If previously persisted message IDs disappear, the conversation was
    compacted. This is a practical indicator of summarization having run.
    """
    config = {"configurable": {"thread_id": thread_id}}

    previous_state = agent.get_state(config)
    previous_messages = previous_state.values.get("messages", [])
    previous_ids = message_ids(previous_messages)

    response = agent.invoke(
        {"messages": [HumanMessage(content=question)]},
        config=config,
    )

    current_state = agent.get_state(config)
    current_messages = current_state.values.get("messages", [])
    current_ids = message_ids(current_messages)

    removed_ids = previous_ids - current_ids
    summarization_detected = bool(removed_ids)

    return (
        response,
        summarization_detected,
        len(previous_messages),
        len(current_messages),
    )


def run_tests() -> None:
    """Run the sample conversation and report summarization per turn."""
    agent = build_summarizing_agent()

    print("Starting summarization test")
    print(f"Summarization trigger: {SUMMARY_TRIGGER_TOKENS:,} tokens")
    print(f"Messages retained after summary: {MESSAGES_TO_KEEP}")
    print("-" * 65)

    for turn, question in enumerate(TEST_QUESTIONS, start=1):
        (
            response,
            summarization_detected,
            previous_count,
            current_count,
        ) = ask_question(question, agent)

        messages = response.get("messages", [])
        ai_messages = [
            message
            for message in messages
            if isinstance(message, AIMessage) and message.content
        ]

        # print(f"\nTurn {turn}: {question}")
        # if ai_messages:
        #     print(f"Assistant: {ai_messages[-1].content}")
        # else:
        #     print("Assistant: No text response found.")

        status = "YES - likely triggered" if summarization_detected else "NO"
        print(f"Summarization kicked in: {status}")
        print(f"Persisted messages before turn: {previous_count}")
        print(f"Persisted messages after turn:  {current_count}")
        print(f"Reported token usage this turn: {get_token_usage(response)}")

    print("\nTest conversation completed.")
    print(
        "\nDetection note: this script reports YES when previously checkpointed "
        "message IDs are removed from the persisted state. That is a practical "
        "signal of conversation compaction, not a direct middleware event hook."
    )


if __name__ == "__main__":
    run_tests()
