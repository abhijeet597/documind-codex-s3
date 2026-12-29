"""Starts the server the way Codex does and calls its tools."""
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = str(Path(__file__).with_name("support_server.py"))


async def main():
    params = StdioServerParameters(command=sys.executable, args=[SERVER])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            print("Tools:", ", ".join(tool.name for tool in tools))
            for order_id in ("ORD-1002", "ORD-1004"):
                result = await session.call_tool("get_order", {"order_id": order_id})
                print(order_id, "->", " ".join(result.content[0].text.split()))


asyncio.run(main())
