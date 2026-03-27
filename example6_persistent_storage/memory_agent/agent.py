from datetime import datetime
from google.adk.agents import Agent


def setup_state(callback_context):
    """Initialize default state if not present."""
    state = callback_context.state
    if "username" not in state:
        state["username"] = "Alex"
    if "reminders" not in state:
        state["reminders"] = []
    return None


def add_reminder(reminder: str, tool_context) -> dict:
    """Adds a new reminder to the user's reminder list.
    Call this when the user asks to add or set a reminder."""
    reminders = list(tool_context.state.get("reminders", []))
    reminders.append({
        "text": reminder,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    tool_context.state["reminders"] = reminders
    return {
        "action": "added",
        "reminder": reminder,
        "total_reminders": len(reminders),
        "message": f"Reminder added: '{reminder}'"
    }


def remove_reminder(index: int, tool_context) -> dict:
    """Removes a reminder by its 1-based number.
    Call this when the user asks to remove or delete a reminder."""
    reminders = list(tool_context.state.get("reminders", []))
    if not reminders:
        return {"error": "No reminders to remove."}
    if index < 1 or index > len(reminders):
        return {"error": f"Invalid number. You have {len(reminders)} reminder(s)."}
    removed = reminders.pop(index - 1)
    tool_context.state["reminders"] = reminders
    return {
        "action": "removed",
        "reminder": removed["text"],
        "remaining": len(reminders),
        "message": f"Removed: '{removed['text']}'"
    }


def list_reminders(tool_context) -> dict:
    """Lists all current reminders.
    Call this when the user asks to see or show their reminders."""
    reminders = tool_context.state.get("reminders", [])
    if not reminders:
        return {"reminders": [], "message": "You have no reminders."}
    formatted = [
        f"{i+1}. {r['text']} (added: {r['created_at']})"
        for i, r in enumerate(reminders)
    ]
    return {"reminders": formatted, "count": len(reminders)}


root_agent = Agent(
    name="memory_agent",
    model="gemini-2.5-flash",
    description="A personal assistant that remembers reminders across sessions using persistent storage.",
    instruction="""You are MemoryBot, a helpful assistant that manages reminders.

    User: {username}
    Current reminders: {reminders}

    You can:
    - Add a reminder (use add_reminder tool)
    - Remove a reminder by number (use remove_reminder tool)
    - Show all reminders (use list_reminders tool)

    After any change, always show the updated reminder list.
    Be friendly and address the user by name.""",
    tools=[add_reminder, remove_reminder, list_reminders],
    before_agent_callback=setup_state
)
