"""Testing directly with mcp client
"""
import asyncio
import sys
from pathlib import Path
from mcp import Client

async def main():
    async with Client("http://127.0.0.1:18001/mcp") as client:
        result = await client.list_tools()
        for tool in result.tools:
            print(tool.name)

        result = await client.call_tool("get_price", {"product": "laptop"})
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
