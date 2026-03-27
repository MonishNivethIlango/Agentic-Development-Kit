"""
Example 6 - Demonstrates persistent storage using DatabaseSessionService.
Reminders survive across multiple runs of this script.
Run with:  python main.py
"""
import asyncio
import uuid
from dotenv import load_dotenv
load_dotenv("memory_agent/.env")

from google.adk import Runner
from google.adk.sessions import DatabaseSessionService
from google.genai import types
from memory_agent.agent import root_agent

APP_NAME = "memory_agent"
USER_ID = "demo_user"
DB_URL = "sqlite+aiosqlite:///memory_agent_data.db"

initial_state = {
    "username": "Alex",
    "reminders": []
}

session_service = DatabaseSessionService(db_url=DB_URL)


async def main():
    # Resolve session inside async context so all awaits work properly
    existing_sessions = await session_service.list_sessions(
        app_name=APP_NAME,
        user_id=USER_ID
    )

    if existing_sessions and len(existing_sessions.sessions) > 0:
        session_id = existing_sessions.sessions[0].id
        print(f"Resuming existing session: {session_id}")
    else:
        session = await session_service.create_session(
            app_name=APP_NAME,
            user_id=USER_ID,
            state=initial_state
        )
        session_id = session.id
        print(f"New session created: {session_id}")

    runner = Runner(
        agent=root_agent,
        app_name=APP_NAME,
        session_service=session_service
    )

    async def send_message(text: str):
        message = types.Content(role="user", parts=[types.Part(text=text)])
        async for event in runner.run_async(
            user_id=USER_ID,
            session_id=session_id,
            new_message=message
        ):
            if event.is_final_response:
                print(f"\nAgent: {event.content.parts[0].text}")
    print("=" * 50)
    print("Example 6 - Persistent Storage Demo")
    print("Reminders are saved to SQLite and survive restarts!")
    print("=" * 50)
    print("\nTry:")
    print("  'Add a reminder to buy milk'")
    print("  'Add a reminder to call the dentist'")
    print("  'Show my reminders'")
    print("  'Remove reminder 1'")
    print("  (Restart the script - your reminders will still be there!)")
    print("\nType 'quit' to exit")
    print("-" * 50)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ("quit", "exit"):
            break
        if user_input:
            await send_message(user_input)


if __name__ == "__main__":
    asyncio.run(main())
