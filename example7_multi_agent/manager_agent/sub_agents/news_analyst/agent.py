from google.adk.agents import Agent
from google.adk.tools import google_search


news_analyst_agent = Agent(
    name="news_analyst",
    model="gemini-2.5-flash",
    description="A news analyst that searches for and summarizes the latest news on any topic.",
    instruction="""You are a professional news analyst.
    Use the google_search tool to find the latest news and information on the topic the user asks about.
    Summarize the top findings clearly and concisely in 3-5 bullet points.
    Always cite the source if available.
    Only handle news research - for other requests, the manager agent should handle it.""",
    tools=[google_search]
)
