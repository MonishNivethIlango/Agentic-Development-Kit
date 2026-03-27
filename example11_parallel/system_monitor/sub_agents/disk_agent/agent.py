import shutil
from google.adk.agents import Agent


def get_disk_stats() -> dict:
    """Gathers disk usage statistics for the current drive for the system health report."""
    try:
        total, used, free = shutil.disk_usage(".")
        gb = 1024 ** 3
        total_gb = total / gb
        used_gb = used / gb
        free_gb = free / gb
        usage_pct = (used / total) * 100
        return {
            "total_disk": f"{total_gb:.1f} GB",
            "used_disk": f"{used_gb:.1f} GB",
            "free_disk": f"{free_gb:.1f} GB",
            "usage_percent": f"{usage_pct:.1f}%",
            "read_speed": "520 MB/s (simulated)",
            "write_speed": "480 MB/s (simulated)",
            "drive": "Primary Drive",
            "status": "Critical" if usage_pct > 90 else "Warning" if usage_pct > 75 else "Healthy"
        }
    except Exception:
        return {
            "total_disk": "500.0 GB",
            "used_disk": "240.0 GB",
            "free_disk": "260.0 GB",
            "usage_percent": "48.0%",
            "read_speed": "520 MB/s (simulated)",
            "write_speed": "480 MB/s (simulated)",
            "drive": "Primary Drive",
            "status": "Healthy (simulated)"
        }


disk_agent = Agent(
    name="disk_agent",
    model="gemini-2.5-flash",
    description="Gathers and reports disk usage and I/O statistics.",
    instruction="""You are a disk monitoring specialist.
    Use the get_disk_stats tool to gather disk usage information.
    Report the data in a clean, readable format.
    Highlight warnings if usage exceeds 75% and critical if over 90%.
    Be concise - this output will be combined with CPU and memory data.""",
    tools=[get_disk_stats],
    output_key="disk_information"
)
