import platform
from google.adk.agents import Agent


def get_memory_stats() -> dict:
    """Gathers RAM and memory usage statistics for the system health report."""
    try:
        import ctypes
        if platform.system() == "Windows":
            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("sullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]
            mem = MEMORYSTATUSEX()
            mem.dwLength = ctypes.sizeof(mem)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(mem))
            total_gb = mem.ullTotalPhys / (1024 ** 3)
            avail_gb = mem.ullAvailPhys / (1024 ** 3)
            used_gb = total_gb - avail_gb
            usage_pct = mem.dwMemoryLoad
            return {
                "total_ram": f"{total_gb:.1f} GB",
                "used_ram": f"{used_gb:.1f} GB",
                "available_ram": f"{avail_gb:.1f} GB",
                "usage_percent": f"{usage_pct}%",
                "virtual_memory_total": f"{mem.ullTotalPageFile / (1024**3):.1f} GB",
                "status": "Warning" if usage_pct > 85 else "Healthy"
            }
    except Exception:
        pass

    # Fallback: return simulated data
    return {
        "total_ram": "16.0 GB",
        "used_ram": "8.5 GB",
        "available_ram": "7.5 GB",
        "usage_percent": "53%",
        "virtual_memory_total": "32.0 GB (page file)",
        "status": "Healthy (simulated)"
    }


memory_agent = Agent(
    name="memory_agent",
    model="gemini-2.5-flash",
    description="Gathers and reports RAM and memory usage statistics.",
    instruction="""You are a memory usage monitoring specialist.
    Use the get_memory_stats tool to gather RAM information.
    Report the data in a clean, readable format.
    Highlight warnings if usage exceeds 85%.
    Be concise - this output will be combined with CPU and disk data.""",
    tools=[get_memory_stats],
    output_key="memory_information"
)
