
import asyncio
import os

from dotenv import load_dotenv
from mcp.server import MCPServer
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain_core.messages import HumanMessage


load_dotenv()


async def main():

    # Connect to the MCP server
    async with MCPAdapter("http://localhost:18001/mcp") as mcp:

        # Retrieve MCP tools
        tools = await mcp.list_tools()

        print("Available MCP tools:")
        for tool in tools:
            print(f"- {tool.name}")

        # Load model configuration
        provider = os.getenv("MODEL_PROVIDER")
        model = os.getenv("MODEL_NAME")

        if not provider or not model:
            raise EnvironmentError(
                "Set MODEL_PROVIDER and MODEL_NAME in your .env file."
            )

        model_name = f"{provider}:{model}"

        print(f"\nUsing model: {model_name}")

        # Create LangChain agent
        agent = create_agent(
            model=model_name,
            tools=tools,
            system_prompt=(
                "You are a shopping assistant. "
                "Always use the available MCP tools to retrieve "
                "product prices and stock information. "
                "Never guess or invent product information."
            )
        )

        # Invoke agent asynchronously
        result = await agent.ainvoke({
            "messages": [
                HumanMessage(
                    content=(
                        "What is the price of the laptop? "
                        "How many laptops are available in stock?",
                        "What would be price of a mouse"
                    )
                )
            ]
        })

        # Display final response
        print("\nAgent Response:")
        print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
