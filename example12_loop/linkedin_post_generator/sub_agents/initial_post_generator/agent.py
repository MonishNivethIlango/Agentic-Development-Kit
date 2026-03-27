from google.adk.agents import Agent


initial_post_generator_agent = Agent(
    name="initial_post_generator",
    model="gemini-2.5-flash",
    description="Creates an initial LinkedIn post draft about a given topic.",
    instruction="""You are a LinkedIn content creator specializing in professional thought leadership posts.

    The user will provide a topic. Create a compelling LinkedIn post about it.

    Post requirements:
      - Start with a powerful hook (first line must grab attention)
      - Use short paragraphs (2-3 sentences max each) for readability
      - Share a concrete insight, story, lesson, or tip
      - Include a call-to-action or question at the end to encourage engagement
      - End with 4-5 relevant hashtags on their own line
      - Target length: around 1200 characters (this will be refined by the reviewer)
      - Professional yet conversational tone

    Output ONLY the post text. Do not include any meta-commentary, labels, or "here is the post" preamble.
    Start directly with the first line of the post.""",
    output_key="current_post"
)
