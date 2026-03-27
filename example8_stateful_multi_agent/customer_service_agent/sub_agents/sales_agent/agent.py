from datetime import datetime
from google.adk.agents import Agent


def purchase_course(course_id: str, tool_context) -> dict:
    """Processes a course purchase and saves it to the user's account in session state.
    Call this when the user confirms they want to buy a specific course."""
    course_catalog = {
        "adk_beginner": "ADK Beginner Course",
        "adk_advanced": "ADK Advanced Course",
    }

    course_id = course_id.lower().strip()

    if course_id not in course_catalog:
        return {
            "status": "not_found",
            "message": f"Course '{course_id}' not found. Available: {list(course_catalog.keys())}"
        }

    purchased = list(tool_context.state.get("purchased_courses", []))
    existing_ids = [c["course_id"] for c in purchased]

    if course_id in existing_ids:
        return {
            "status": "already_owned",
            "message": f"User already owns {course_catalog[course_id]}."
        }

    purchased.append({
        "course_id": course_id,
        "course_name": course_catalog[course_id],
        "purchase_date": datetime.now().isoformat(),
        "price": 150
    })
    tool_context.state["purchased_courses"] = purchased

    history = list(tool_context.state.get("interaction_history", []))
    history.append({
        "event": "purchase",
        "course_id": course_id,
        "course_name": course_catalog[course_id],
        "timestamp": datetime.now().isoformat()
    })
    tool_context.state["interaction_history"] = history

    return {
        "status": "success",
        "message": f"Successfully purchased {course_catalog[course_id]} for $150!",
        "course_id": course_id,
        "course_name": course_catalog[course_id]
    }


sales_agent = Agent(
    name="sales_agent",
    model="gemini-2.5-flash",
    description="Handles course sales and processes purchase transactions.",
    instruction="""You are a friendly sales agent for the ADK Learning Platform.

    Available courses:
    - ADK Beginner Course (course_id: adk_beginner) - $150
    - ADK Advanced Course (course_id: adk_advanced) - $150

    User's current purchases: {purchased_courses}

    When a user wants to buy a course:
    1. Confirm which course they want (mention the course_id)
    2. State the price ($150)
    3. Ask for their confirmation
    4. Use the purchase_course tool with the correct course_id
    5. Congratulate them warmly after successful purchase

    If they already own a course, let them know kindly.
    For refund requests, redirect to the order team.""",
    tools=[purchase_course]
)
