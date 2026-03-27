from google.adk.agents import Agent


def count_characters(text: str, tool_context) -> dict:
    """Counts characters in the provided text and checks if it meets LinkedIn length requirements (1000-1500 chars).
    Call this to validate the length of the current LinkedIn post."""
    MIN_LENGTH = 1000
    MAX_LENGTH = 1500
    char_count = len(text)

    if char_count < MIN_LENGTH:
        tool_context.state["review_status"] = "fail"
        return {
            "status": "fail",
            "char_count": char_count,
            "reason": (
                f"Post is too short: {char_count} characters. "
                f"Need at least {MIN_LENGTH}. Add {MIN_LENGTH - char_count} more characters."
            )
        }
    elif char_count > MAX_LENGTH:
        tool_context.state["review_status"] = "fail"
        return {
            "status": "fail",
            "char_count": char_count,
            "reason": (
                f"Post is too long: {char_count} characters. "
                f"Maximum is {MAX_LENGTH}. Remove {char_count - MAX_LENGTH} characters."
            )
        }
    else:
        tool_context.state["review_status"] = "pass"
        return {
            "status": "pass",
            "char_count": char_count,
            "reason": f"Length is acceptable: {char_count} characters (within 1000-1500 range)."
        }


def exit_loop(tool_context) -> dict:
    """Signals that the post has met all quality requirements and exits the refinement loop.
    Call this ONLY when the post passes both the length check AND quality review."""
    tool_context.actions.escalate = True
    return {
        "status": "approved",
        "message": "Post approved. Exiting refinement loop."
    }


post_reviewer_agent = Agent(
    name="post_reviewer",
    model="gemini-2.5-flash",
    description="Reviews LinkedIn posts for length and content quality, exits loop when satisfied.",
    instruction="""You are a LinkedIn post quality reviewer.

    The current post to review is:
    {current_post}

    Follow these review steps in order:

    STEP 1 - Length check:
      Use count_characters to check the length of the content in {current_post}.

    STEP 2 - Content quality check:
      Evaluate the post for these criteria:
        HOOK:      Does the first line immediately grab attention?
        TONE:      Is it professional yet conversational?
        VALUE:     Does it provide a concrete insight, story, or lesson?
        HASHTAGS:  Are there 4-5 relevant hashtags at the end?
        CTA:       Does it end with a call-to-action or engaging question?

    STEP 3 - Final decision:
      IF count_characters returned "pass" AND all 5 content criteria are satisfied:
        - Call exit_loop tool
        - Output: "APPROVED: Post meets all quality requirements."

      IF count_characters returned "fail" OR any content criteria fails:
        - DO NOT call exit_loop
        - Output in EXACTLY this format:
          NEEDS_IMPROVEMENT
          LENGTH: pass/fail - [reason from count_characters]
          HOOK: pass/fail - [reason]
          TONE: pass/fail - [reason]
          VALUE: pass/fail - [reason]
          HASHTAGS: pass/fail - [reason]
          CTA: pass/fail - [reason]
          ACTION REQUIRED: [specific numbered instructions for the refiner]""",
    tools=[count_characters, exit_loop],
    output_key="review_feedback"
)
