from datetime import datetime
from google.adk.agents import Agent


def get_current_time() -> dict:
    """Retrieves the current date and time. Call this whenever the user asks for the current time or date."""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return {"current_time": current_time}


def get_day_of_week() -> dict:
    """Returns the current day of the week. Call this when the user asks what day it is."""
    day = datetime.now().strftime("%A")
    return {"day_of_week": day}


def calculate(expression: str) -> dict:
    """Evaluates a basic math expression and returns the result. Call this when the user asks to calculate something.
    Only supports basic arithmetic: addition, subtraction, multiplication, division."""
    try:
        allowed = set("0123456789+-*/(). ")
        if not all(c in allowed for c in expression):
            return {"error": "Only basic arithmetic is supported.", "expression": expression}
        result = eval(expression)
        return {"expression": expression, "result": result}
    except Exception as e:
        return {"error": str(e), "expression": expression}


root_agent = Agent(
    name="tool_agent",
    model="gemini-2.5-flash",
    description="A helpful assistant that can tell the time, the day of the week, and do basic math.",
    instruction="""You are a helpful assistant with three tools available:
    - get_current_time: use this when the user asks for the current time or date
    - get_day_of_week: use this when the user asks what day it is
    - calculate: use this when the user asks you to calculate or do math
    Always use the tools when relevant. Do not guess the time or date.""",
    tools=[get_current_time, get_day_of_week, calculate, ]
)
