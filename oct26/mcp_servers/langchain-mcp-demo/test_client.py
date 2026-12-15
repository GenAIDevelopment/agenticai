"""Testing directly with mcp client
"""
import asyncio
import sys
from pathlib import Path
from mcp import Client, StdioServerParameters

async def main():
    params = StdioServerParameters(
        command=sys.executable,
        args=[
            str(Path(__file__).with_name("calculator_server.py").resolve())
        ]
    )

    async with Client(params) as client:
        result = await client.list_tools()
        for tool in result.tools:
            print(tool.name)
        result = await client.call_tool("add", {
            "a": 10.0,
            "b": 10.1
        })
        print(result.content)
        print(result.structured_content)

if __name__ == "__main__":
    asyncio.run(main())