# MCP server for calendar event management.

import json
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("calendar")

EVENTS_FILE = "events.json"


def load_events():

    with open(EVENTS_FILE, "r") as f:
        return json.load(f)


def save_events(events):

    with open(EVENTS_FILE, "w") as f:
        json.dump(events, f, indent=4)


@mcp.tool()
def list_events():

    return load_events()

@mcp.tool()
def add_event(
    title: str,
    date: str,
    time: str,
    color: str
):

    events = load_events()

    new_event = {
        "id": len(events) + 1,
        "title": title,
        "date": date,
        "time": time,
        "color": color
    }

    events.append(new_event)

    save_events(events)

    return new_event

@mcp.tool()
def delete_event(event_id: int):

    events = load_events()

    events = [
        event
        for event in events
        if event["id"] != event_id
    ]

    save_events(events)

    return f"Deleted event {event_id}"

@mcp.tool()
def move_event(
    event_id: int,
    new_date: str,
    new_time: str
):

    events = load_events()

    for event in events:

        if event["id"] == event_id:

            event["date"] = new_date
            event["time"] = new_time

            save_events(events)

            return event

    return "Event not found"

@mcp.tool()
def change_color(
    event_id: int,
    new_color: str
):

    events = load_events()

    for event in events:

        if event["id"] == event_id:

            event["color"] = new_color

            save_events(events)

            return event

    return "Event not found"

if __name__ == "__main__":
    mcp.run()