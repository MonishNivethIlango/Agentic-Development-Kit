from google.genai import types
from google.adk.agents import Agent


def setup_state(callback_context):
    """Set default state values if they are not already present."""
    state = callback_context.state
    if "username" not in state:
        state["username"] = "Alex"
    if "user_preferences" not in state:
        state["user_preferences"] = {
            "favorite_show": "Breaking Bad",
            "hobby": "photography"
        }
    return None


root_agent = Agent(
    name="personal_assistant",
    model="gemini-2.5-flash",
    description="A personal assistant that uses session state to remember user info.",
    instruction="""You are a helpful personal assistant.

    User's name: {username}
    User's preferences: {user_preferences}

    Use this information to give personalized, friendly responses.
    If asked what the user's name is, favorite show, or hobby, answer from the state above.
    Be conversational and reference what you know about the user naturally.""",
    before_agent_callback=setup_state
)
