import asyncio
from unittest import result
from mcp import ClientSession
from mcp.client.stdio import stdio_client
from mcp.client.stdio import StdioServerParameters


async def main():

    server = StdioServerParameters(
        command="python",
        args=["calendar_server.py"]
    )

    async with stdio_client(server) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.call_tool(
    "change_color",
    {
        "event_id": 2,
        "new_color": "purple"
    }
)

print(result)


if __name__ == "__main__":
    asyncio.run(main())