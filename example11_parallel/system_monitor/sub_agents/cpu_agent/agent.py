import os
import platform
from google.adk.agents import Agent


def get_cpu_stats() -> dict:
    """Gathers CPU information and usage statistics for the system health report."""
    return {
        "cpu_count_logical": os.cpu_count() or "Unknown",
        "architecture": platform.machine() or "Unknown",
        "processor": platform.processor() or platform.machine() or "Unknown",
        "python_implementation": platform.python_implementation(),
        "cpu_usage_percent": "38% (simulated peak)",
        "cpu_frequency": "3.2 GHz (simulated)",
        "top_processes": [
            "browser        15%",
            "python         8%",
            "system idle    45%",
            "background     7%"
        ],
        "status": "Healthy"
    }


cpu_agent = Agent(
    name="cpu_agent",
    model="gemini-2.5-flash",
    description="Gathers and reports CPU usage and performance metrics.",
    instruction="""You are a CPU monitoring specialist.
    Use the get_cpu_stats tool to gather CPU information.
    Report the data in a clean, readable format.
    Highlight any performance concerns (e.g. usage > 80% is a warning).
    Be concise - this output will be combined with memory and disk data.""",
    tools=[get_cpu_stats],
    output_key="cpu_information"
)
