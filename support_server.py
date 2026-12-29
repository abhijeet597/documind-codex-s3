"""MCP server that gives an agent two DocuMind tools."""
from mcp.server.fastmcp import FastMCP

from retriever import search
from orders import find_order

mcp = FastMCP("documind")


@mcp.tool()
def search_documents(question: str) -> list[dict]:
    """Find the support documents that best match a question."""
    return search(question)


@mcp.tool()
def get_order(order_id: str) -> dict:
    """Look up one active order by its id, for example ORD-1002."""
    return find_order(order_id) or {"error": "No active order has this id."}


if __name__ == "__main__":
    mcp.run()
