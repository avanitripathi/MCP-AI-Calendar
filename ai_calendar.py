import asyncio

from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters
from bluesmind_client import ask_bluesmind
import json

async def execute_action(action):

    server = StdioServerParameters(
        command="python",
        args=["calendar_server.py"]
    )

    async with stdio_client(server) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            if "tool" in action:

                tool_name = action["tool"]
                params = action["args"]

            else:

                tool_name = action["action"]
                params = {
                    k: v
                    for k, v in action.items()
                    if k != "action"
                }



            print("\nCalling MCP Tool:")
            print(tool_name)
            print(params)

            result = await session.call_tool(
                tool_name,
                params
            )

            print("\nMCP RESULT:")
            print(result)

with open("events.json", "r") as f:
    events = json.load(f)

user_request = input("What would you like to do?\n\n")

prompt = f"""
You are an AI calendar assistant.

Current events:

{events}

Available tools:

list_events()

add_event(title, date, time, color)

delete_event(event_id)

move_event(event_id, new_date, new_time)

change_color(event_id, new_color)

User request:

{user_request}

Respond ONLY as JSON using this exact format:

{{
  "tool": "tool_name",
  "args": {{
    ...
  }}
}}
"""

response = ask_bluesmind(prompt)

print(response)

action = json.loads(response)

print("\nParsed Action:")
print(action)

asyncio.run(
    execute_action(action)
)