from datetime import datetime
from google.adk.agents import Agent
from google.adk.tools import AgentTool
from .sub_agents.funny_nerd.agent import funny_nerd_agent
from .sub_agents.stock_analyst.agent import stock_analyst_agent
from .sub_agents.news_analyst.agent import news_analyst_agent


def get_current_time() -> dict:
    """Returns the current date and time."""
    return {"current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}


root_agent = Agent(
    name="manager_agent",
    model="gemini-2.5-flash",
    description="A smart manager agent that routes requests to specialized sub-agents.",
    instruction="""You are a smart manager agent. Route every request to the right specialist:

    - STOCK prices, stock analysis, buy/sell recommendations  -> stock_analyst
    - JOKES, humor, funny content (nerdy jokes)               -> funny_nerd
    - NEWS, current events, recent happenings                 -> use the news_analyst tool
    - Current DATE or TIME                                    -> use get_current_time directly

    Always delegate to the most appropriate specialist. If a request spans multiple areas,
    handle one at a time and ask the user if they want more help.
    Greet the user warmly when they first arrive.""",
    sub_agents=[stock_analyst_agent, funny_nerd_agent],
    tools=[AgentTool(agent=news_analyst_agent), get_current_time]
)
