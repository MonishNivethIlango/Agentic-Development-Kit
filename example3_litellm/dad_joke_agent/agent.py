import os
import requests
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm


def get_dad_jokes() -> dict:
    """Fetches a random dad joke from an online API. Call this whenever the user asks for a joke."""
    try:
        response = requests.get(
            "https://icanhazdadjoke.com/",
            headers={"Accept": "application/json"},
            timeout=5
        )
        data = response.json()
        return {"joke": data.get("joke", "Why don't scientists trust atoms? Because they make up everything!")}
    except Exception:
        return {"joke": "Why don't scientists trust atoms? Because they make up everything!"}


model = LiteLlm(
    model="openrouter/openai/gpt-4.1",
    api_key=os.environ.get("OPEN_ROUTER_API_KEY")
)

root_agent = Agent(
    name="dad_joke_agent",
    model=model,
    description="An agent that tells dad jokes fetched from an API.",
    instruction="""You are a fun assistant that tells dad jokes.
    Whenever the user asks for a joke, ALWAYS use the get_dad_jokes tool to fetch one.
    Never make up a joke yourself. After telling the joke, ask if they want another one.""",
    tools=[get_dad_jokes]
)
