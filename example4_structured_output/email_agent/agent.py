from pydantic import BaseModel
from google.adk.agents import Agent


class EmailContent(BaseModel):
    subject: str
    body: str


root_agent = Agent(
    name="email_agent",
    model="gemini-2.5-flash",
    description="Generates professional emails based on user requests.",
    instruction="""You are a professional email writing assistant.
    The user will describe the email they need and you will write it.

    You MUST respond with a JSON object containing exactly two fields:
      - "subject": a concise, relevant subject line
      - "body": the full email body including greeting, content, and a professional sign-off

    Tone: business-friendly, formal, concise but complete.
    Do NOT include any text outside the JSON object.""",
    output_schema=EmailContent,
    output_key="email"
)
