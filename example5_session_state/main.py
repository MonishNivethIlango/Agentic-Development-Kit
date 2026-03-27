
import asyncio
import uuid
from dotenv import load_dotenv
load_dotenv("personal_assistant/.env")

from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from personal_assistant.agent import root_agent

APP_NAME = "personal_assistant"
USER_ID = "demo_user"

# Define initial state that will be injected into the session
initial_state = {
    "username": "Alex",
    "user_preferences": {
        "favorite_show": "Breaking Bad",
        "hobby": "photography"
    }
}

session_service = InMemorySessionService()

session = session_service.create_session(
    app_name=APP_NAME,
    user_id=USER_ID,
    session_id=str(uuid.uuid4()),
    state=initial_state
)

runner = Runner(
    agent=root_agent,
    app_name=APP_NAME,
    session_service=session_service
)


async def send_message(text: str):
    message = types.Content(role="user", parts=[types.Part(text=text)])
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=session.id,
        new_message=message
    ):
        if event.is_final_response:
            print(f"\nAgent: {event.content.parts[0].text}")


async def main():
    print("=" * 50)
    print("Example 5 - Session State & Runner Demo")
    print("=" * 50)
    print("Pre-loaded state:")
    print("  username = Alex")
    print("  favorite_show = Breaking Bad")
    print("  hobby = photography")
    print("\nTry asking:")
    print("  'What is my name?'")
    print("  'What is my favorite show?'")
    print("  'What are my hobbies?'")
    print("Type 'quit' to exit")
    print("-" * 50)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ("quit", "exit"):
            break
        if user_input:
            await send_message(user_input)


if __name__ == "__main__":
    asyncio.run(main())
