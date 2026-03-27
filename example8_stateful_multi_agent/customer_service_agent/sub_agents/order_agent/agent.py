from datetime import datetime
from google.adk.agents import Agent


def refund_course(course_id: str, tool_context) -> dict:
    """Processes a course refund and removes it from the user's account.
    Call this only after the user confirms they want a refund."""
    course_id = course_id.lower().strip()
    purchased = list(tool_context.state.get("purchased_courses", []))
    existing = next((c for c in purchased if c["course_id"] == course_id), None)

    if not existing:
        return {
            "status": "not_owned",
            "message": f"No purchase found for '{course_id}'. Cannot process refund."
        }

    purchase_date = datetime.fromisoformat(existing["purchase_date"])
    days_since = (datetime.now() - purchase_date).days

    if days_since > 30:
        return {
            "status": "refund_expired",
            "message": (
                f"Refund window has expired. The purchase was {days_since} days ago. "
                f"Our policy allows refunds within 30 days only."
            )
        }

    updated = [c for c in purchased if c["course_id"] != course_id]
    tool_context.state["purchased_courses"] = updated

    history = list(tool_context.state.get("interaction_history", []))
    history.append({
        "event": "refund",
        "course_id": course_id,
        "course_name": existing["course_name"],
        "timestamp": datetime.now().isoformat()
    })
    tool_context.state["interaction_history"] = history

    return {
        "status": "success",
        "message": (
            f"Refund approved for {existing['course_name']}. "
            f"$150 will be returned to your account within 5-7 business days."
        ),
        "course_id": course_id
    }


order_agent = Agent(
    name="order_agent",
    model="gemini-2.5-flash",
    description="Handles refund requests, order history, and purchase management.",
    instruction="""You are the order management specialist for the ADK Learning Platform.

    User's purchased courses: {purchased_courses}
    Order and interaction history: {interaction_history}

    For REFUND requests:
    1. Check {purchased_courses} to confirm the user owns the course
    2. Verify they are within the 30-day refund window
    3. Ask for explicit confirmation before processing
    4. Use the refund_course tool with the correct course_id
    5. Explain next steps after a successful refund

    For ORDER HISTORY: summarize what is in {interaction_history} in a friendly way.

    For PURCHASE questions about buying new courses, redirect to the sales team.""",
    tools=[refund_course]
)
