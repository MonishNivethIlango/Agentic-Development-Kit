"""
Example 9 - Demonstrates all 6 ADK callback types:
  1. before_agent_callback  - State setup + request tracking
  2. after_agent_callback   - Log request duration
  3. before_model_callback  - Block inappropriate language (guardrail)
  4. after_model_callback   - Word replacement filter
  5. before_tool_callback   - Argument correction + block restricted lookups
  6. after_tool_callback    - Enhance tool response
"""
import re
from datetime import datetime
from google.adk.agents import Agent
from google.genai import types


def get_capital_city(country: str) -> dict:
    """Gets the capital city of a country.
    Call this whenever the user asks about the capital of a country."""
    capitals = {
        "United States": "Washington D.C.",
        "France": "Paris",
        "Germany": "Berlin",
        "Japan": "Tokyo",
        "Australia": "Canberra",
        "Canada": "Ottawa",
        "Brazil": "Brasilia",
        "India": "New Delhi",
        "China": "Beijing",
        "United Kingdom": "London",
        "Italy": "Rome",
        "Spain": "Madrid",
        "Mexico": "Mexico City",
        "Argentina": "Buenos Aires",
        "South Korea": "Seoul",
    }
    result = capitals.get(country, f"Capital not found for '{country}'. Try the full country name.")
    return {"country": country, "capital": result}


# ─────────────────────────────────────────────────────────────
# 1 & 2 - AGENT CALLBACKS
# ─────────────────────────────────────────────────────────────

def before_agent(callback_context) -> types.Content | None:
    """Runs BEFORE any agent logic. Sets up request tracking in state."""
    state = callback_context.state
    if "agent_name" not in state:
        state["agent_name"] = "callback_agent"
    state["request_counter"] = state.get("request_counter", 0) + 1
    state["request_start_time"] = datetime.now().isoformat()
    print(f"\n[before_agent] --- Request #{state['request_counter']} started ---")
    return None  # None = continue normally


def after_agent(callback_context) -> types.Content | None:
    """Runs AFTER agent logic completes. Logs the request duration."""
    state = callback_context.state
    start_str = state.get("request_start_time")
    if start_str:
        duration = (datetime.now() - datetime.fromisoformat(start_str)).total_seconds()
        print(f"[after_agent] Request #{state.get('request_counter', '?')} completed in {duration:.3f}s.")
    return None  # None = return agent's response unchanged


# ─────────────────────────────────────────────────────────────
# 3 & 4 - MODEL CALLBACKS
# ─────────────────────────────────────────────────────────────

def before_model(callback_context, llm_request) -> types.Content | None:
    """Runs BEFORE the LLM is called. Blocks messages with inappropriate words."""
    user_message = None
    for content in reversed(llm_request.contents or []):
        if content.role == "user" and content.parts:
            user_message = content.parts[0].text
            break

    blocked_words = ["sucks", "hate", "stupid", "idiot"]
    if user_message and any(word in user_message.lower() for word in blocked_words):
        print(f"[before_model] BLOCKED: message contained inappropriate language.")
        # Returning a Content object SKIPS the LLM call entirely
        return types.Content(
            role="model",
            parts=[types.Part(text=(
                "I'm not able to respond to messages containing inappropriate language. "
                "Please rephrase your question politely."
            ))]
        )
    return None  # None = send the request to the LLM normally


def after_model(callback_context, llm_response) -> types.Content | None:
    """Runs AFTER the LLM responds. Replaces certain words in the response."""
    replacements = {
        "problem": "challenge",
        "difficult": "complex",
        "impossible": "very challenging",
    }

    if not llm_response or not llm_response.content or not llm_response.content.parts:
        return None

    text = llm_response.content.parts[0].text
    modified = False
    for old, new in replacements.items():
        if old in text.lower():
            text = re.sub(re.escape(old), new, text, flags=re.IGNORECASE)
            modified = True

    if modified:
        print(f"[after_model] Word replacements applied to response.")
        # Returning a new Content object REPLACES the LLM's response
        return types.Content(role="model", parts=[types.Part(text=text)])
    return None  # None = use the LLM response unchanged


# ─────────────────────────────────────────────────────────────
# 5 & 6 - TOOL CALLBACKS
# ─────────────────────────────────────────────────────────────

def before_tool(tool, args, tool_context) -> dict | None:
    """Runs BEFORE a tool executes. Validates and corrects tool arguments."""
    if tool.name == "get_capital_city":
        country = args.get("country", "")

        # Auto-correct common alias
        if country.lower() in ("america", "usa", "us"):
            print(f"[before_tool] Auto-correcting '{country}' -> 'United States'")
            args["country"] = "United States"
            return None  # None = proceed with corrected args

        # Block restricted lookups
        if country == "Restricted":
            print(f"[before_tool] BLOCKED: Restricted country lookup attempted.")
            # Returning a dict SKIPS the tool and uses this as the result
            return {"result": "Access denied. This country lookup is restricted."}

    return None  # None = run the tool normally


def after_tool(tool, args, tool_context, tool_response) -> dict | None:
    """Runs AFTER a tool returns. Enhances specific tool results."""
    if tool.name == "get_capital_city":
        capital = tool_response.get("capital", "")
        if "Washington D.C." in capital:
            print(f"[after_tool] Enhancing Washington D.C. response.")
            # Returning a new dict REPLACES the tool's response
            return {
                **tool_response,
                "capital": f"{capital} (The nation's capital!)",
                "fun_fact": "Washington D.C. is not part of any U.S. state."
            }
    return None  # None = use the tool's original response unchanged


# ─────────────────────────────────────────────────────────────
# AGENT DEFINITION
# ─────────────────────────────────────────────────────────────

root_agent = Agent(
    name="callback_agent",
    model="gemini-2.5-flash",
    description="Demonstrates all 6 ADK callback types with real examples.",
    instruction="""You are a helpful assistant that can answer general questions
    and look up capital cities of countries.

    When the user asks about a country's capital, use the get_capital_city tool.

    Be friendly, concise, and informative.

    Demo tips for the user:
    - Try asking: 'What is the capital of America?' (before_tool corrects 'America')
    - Try asking: 'What is the capital of the United States?' (after_tool adds fun fact)
    - Try asking something with the word 'problem' (after_model replaces it)
    - Try sending a message with the word 'sucks' (before_model blocks it)""",
    tools=[get_capital_city],
    before_agent_callback=before_agent,
    after_agent_callback=after_agent,
    before_model_callback=before_model,
    after_model_callback=after_model,
    before_tool_callback=before_tool,
    after_tool_callback=after_tool
)
