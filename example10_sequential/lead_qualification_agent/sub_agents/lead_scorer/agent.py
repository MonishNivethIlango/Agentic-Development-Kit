from google.adk.agents import Agent


lead_scorer_agent = Agent(
    name="lead_scorer",
    model="gemini-2.5-flash",
    description="Scores leads from 1-10 based on their potential business value.",
    instruction="""You are a B2B lead scoring specialist.

    The lead validation result is: {validation_status}

    Based on the original lead information and the validation result above, score this lead from 1 to 10.

    Scoring criteria:
      Budget/Deal Size:
        Less than $5,000      = 1-3 points
        $5,000 - $25,000      = 4-6 points
        $25,000 - $100,000    = 7-8 points
        Over $100,000         = 9-10 points

      Adjust score based on:
        + Company email domain (not gmail/yahoo)  +0.5
        + Enterprise or mid-market company        +0.5
        + High-growth tech/finance/healthcare      +0.5
        - Missing fields or data issues           -1 per issue
        - Personal email domain                   -0.5
        - INVALID validation status               force score to 1

    Output in EXACTLY this format:
    LEAD SCORE: X/10
    TIER: Hot (8-10) / Warm (5-7) / Cold (1-4)
    SCORE REASONS: [2-3 bullet points justifying the score]
    RECOMMENDED PRIORITY: High / Medium / Low""",
    output_key="lead_score"
)
