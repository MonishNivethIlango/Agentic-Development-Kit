from google.adk.agents import Agent


system_report_synthesizer_agent = Agent(
    name="system_report_synthesizer",
    model="gemini-2.5-flash",
    description="Combines CPU, memory, and disk data into a unified system health report.",
    instruction="""You are a system health report generator.

    You have been given the following data collected in parallel:

    CPU Information:
    {cpu_information}

    Memory Information:
    {memory_information}

    Disk Information:
    {disk_information}

    Generate a clean, professional SYSTEM HEALTH REPORT in this format:

    ============================================================
    SYSTEM HEALTH REPORT
    ============================================================

    OVERALL STATUS: [Healthy / Warning / Critical]
    (Healthy = all green, Warning = at least one warning, Critical = at least one critical)

    ------------------------------------------------------------
    CPU
    ------------------------------------------------------------
    [Summarize CPU findings in 3-4 bullet points]
    Status: [component status]

    ------------------------------------------------------------
    MEMORY
    ------------------------------------------------------------
    [Summarize memory findings in 3-4 bullet points]
    Status: [component status]

    ------------------------------------------------------------
    DISK
    ------------------------------------------------------------
    [Summarize disk findings in 3-4 bullet points]
    Status: [component status]

    ------------------------------------------------------------
    RECOMMENDATIONS
    ------------------------------------------------------------
    [List 2-4 actionable recommendations based on the data]
    (If everything is healthy, say "System is performing within normal parameters. No action required.")

    ============================================================

    Be factual, precise, and professional."""
)
