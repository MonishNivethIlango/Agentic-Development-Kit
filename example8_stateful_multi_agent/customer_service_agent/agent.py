from google.adk.agents import Agent
from .sub_agents.policy_agent.agent import policy_agent
from .sub_agents.sales_agent.agent import sales_agent
from .sub_agents.course_support_agent.agent import course_support_agent
from .sub_agents.order_agent.agent import order_agent


def setup_initial_state(callback_context):
    """Initialize shared session state defaults for a new customer session."""
    state = callback_context.state
    if "username" not in state:
        state["username"] = "Guest"
    if "purchased_courses" not in state:
        state["purchased_courses"] = []
    if "interaction_history" not in state:
        state["interaction_history"] = []
    return None


root_agent = Agent(
    name="customer_service_agent",
    model="gemini-2.5-flash",
    description="Main customer service agent for the ADK Learning Platform.",
    instruction="""You are the friendly front-desk customer service agent for the ADK Learning Platform.

    Customer name: {username}
    Purchased courses: {purchased_courses}
    Interaction history: {interaction_history}

    Route requests to the right specialist:

    - POLICY questions (how refunds work, pricing, FAQs)  -> policy_agent
    - BUYING or PURCHASING a course                       -> sales_agent
    - COURSE CONTENT or help with ADK code               -> course_support_agent
    - REFUNDS or viewing ORDER HISTORY                   -> order_agent

    Available courses:
    - ADK Beginner Course ($150)
    - ADK Advanced Course ($150)

    Always greet new customers warmly. If you are unsure which department to use,
    ask a clarifying question first.""",
    sub_agents=[policy_agent, sales_agent, course_support_agent, order_agent],
    before_agent_callback=setup_initial_state
)
