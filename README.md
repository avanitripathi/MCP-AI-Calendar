# AI Calendar Agent

An AI-powered calendar agent that uses natural language to manage calendar events. The system leverages a Large Language Model (BluesMind) together with the Model Context Protocol (MCP) to translate user requests into executable calendar operations and immediately reflect those changes in a Google Calendar-inspired web interface.

---

## Features

- Create events using natural language
- Reschedule existing events
- Delete events
- BluesMind LLM reasoning
- MCP tool execution
- Persistent JSON event storage
- Interactive calendar interface

---

## Tech Stack

- Python
- HTML
- CSS
- JavaScript
- BluesMind LLM
- Model Context Protocol (MCP)
- JSON

---

# System Architecture

```
User
   │
   ▼
Natural Language Request
   │
   ▼
BluesMind LLM
   │
   ▼
Structured MCP Tool Call
   │
   ▼
Calendar MCP Server
   │
   ▼
events.json
   │
   ▼
Calendar Web Interface
```

---

# Demonstration

## 1. Calendar Homepage

A clean Google Calendar-inspired interface displaying the user's schedule.

![Homepage](images/calendar-homepage.png)

---

## 2. Creating an Event

The user asks the AI to create a new meeting using natural language.

![Add Event](images/add-project-review.png)

---

## 3. Calendar Updated

The new event immediately appears in the calendar after the MCP tool executes.

![Calendar After Add](images/project-review-visual1.png)

---

## 4. Rescheduling an Event

The AI interprets another natural language request and moves the meeting to a different time.

![Reschedule](images/rescheduling-project-review.png)

---

## 5. Updated Schedule

The calendar refreshes to display the meeting in its new time slot.

![Calendar After Reschedule](images/project-review-visual2.png)

---

## 6. Deleting an Event

The user removes the meeting using another natural language command.

![Delete Event](images/delete-project-review.png)

---

## 7. Final Calendar

The calendar updates once more, showing that the event has been removed.

![Calendar After Delete](images/project-review-visual3.png)

---

# Project Structure

```text
mcp_calendar/
│
├── ai_calendar.py
├── calendar_server.py
├── bluesmind_client.py
├── events.json
├── index.html
├── script.js
├── style.css
├── images/
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/avanitripathi/AI-Calendar-Agent.git
```

Move into the project

```bash
cd AI-Calendar-Agent
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
BLUESMIND_API_KEY=
BLUESMIND_BASE_URL=
BLUESMIND_MODEL=
```

Run the AI agent

```bash
python ai_calendar.py
```

Start the frontend

```bash
python -m http.server 8000
```

Open

```
http://127.0.0.1:8000
```

---

# Future Improvements

- Google Calendar API integration
- Recurring events
- Drag-and-drop scheduling
- Weekly and monthly views
- Event reminders
- Multiple calendar support
- User authentication
- Voice input

---

# Inspiration

This project explores how Large Language Models can function as autonomous software agents by combining natural language understanding with the Model Context Protocol (MCP). The interface is inspired by Google Calendar while demonstrating AI-driven tool use, structured reasoning, and real-time calendar manipulation.