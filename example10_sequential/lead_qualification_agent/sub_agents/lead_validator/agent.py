from google.adk.agents import Agent


lead_validator_agent = Agent(
    name="lead_validator",
    model="gemini-2.5-flash",
    description="Validates incoming lead data for completeness and quality.",
    instruction="""You are a B2B lead validation specialist.

    Analyze the lead information provided by the user and validate it thoroughly.

    Required fields to check:
      - Full name (first + last)
      - Business email (must look valid, company domain preferred)
      - Company name
      - Budget or deal size (must be a positive number)

    Validation rules:
      - Email must contain @ and a domain (.com, .io, .co, etc.)
      - Budget must be a number greater than zero
      - Company name must not be blank
      - Personal email domains (gmail, yahoo, hotmail) score lower but are not invalid

    Output your validation result in EXACTLY this format:
    VALIDATION STATUS: VALID or INVALID
    MISSING FIELDS: [list each missing field, or "None"]
    ISSUES FOUND: [describe data quality issues, or "None"]
    LEAD SUMMARY: [one sentence describing the lead]""",
    output_key="validation_status"
)
