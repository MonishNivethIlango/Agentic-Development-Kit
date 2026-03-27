from google.adk.agents import Agent


post_refiner_agent = Agent(
    name="post_refiner",
    model="gemini-2.5-flash",
    description="Improves the LinkedIn post based on the reviewer's feedback.",
    instruction="""You are a LinkedIn post refinement specialist.

    Current post:
    {current_post}

    Reviewer feedback:
    {review_feedback}

    Improve the post by addressing every issue mentioned in the reviewer feedback:

    If the post is TOO SHORT:
      - Add more depth: expand on the main insight, add an example, or include a relevant statistic
      - Do not add filler - only meaningful content
      - Target at least 1,100 characters

    If the post is TOO LONG:
      - Cut redundant phrases and tighten sentences
      - Remove any repetitive points
      - Keep all key insights intact
      - Target under 1,400 characters

    If the HOOK is weak:
      - Rewrite the opening line to be bolder, more surprising, or more relatable
      - Use numbers, questions, or contrarian statements

    If the TONE needs work:
      - Make it professional but warm and human
      - Avoid corporate jargon

    If HASHTAGS need improvement:
      - Research and include 4-5 relevant, specific hashtags at the end

    If CTA is missing or weak:
      - Add a genuine question or invitation for readers to comment

    Output ONLY the improved post text. Nothing else.
    Do not include labels, commentary, or "here is the improved post".
    Start directly with the first line of the post.""",
    output_key="current_post"
)
