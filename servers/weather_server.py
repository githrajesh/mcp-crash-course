from typing import List
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(city: str) -> str:
    """Get the weather for a city"""
    return f"Host aas hell"

if __name__ == "__main__":
    mcp.run(transport="sse")