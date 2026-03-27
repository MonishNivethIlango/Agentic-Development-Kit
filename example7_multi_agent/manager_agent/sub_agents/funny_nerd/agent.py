import random
from google.adk.agents import Agent


def get_nerd_joke(topic: str) -> dict:
    """Gets a nerd/tech/science/math joke about a given topic.
    Call this whenever the user wants to hear a joke."""
    jokes = {
        "programming": [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "A SQL query walks into a bar, walks up to two tables and asks 'Can I join you?'",
            "Why do Java developers wear glasses? Because they don't C#!",
        ],
        "science": [
            "A neutron walks into a bar. 'How much for a beer?' Bartender: 'For you, no charge!'",
            "Why can't you trust an atom? Because they make up everything!",
        ],
        "math": [
            "Why was the math book sad? Because it had too many problems.",
            "Parallel lines have so much in common. It's a shame they'll never meet.",
            "I would tell you a joke about infinity, but I don't know where to start.",
        ],
        "networking": [
            "I would tell you a joke about UDP, but you might not get it.",
            "I would tell you a TCP joke, but I'd have to keep repeating it until you got it.",
        ],
    }

    topic_lower = topic.lower()
    for key, joke_list in jokes.items():
        if key in topic_lower:
            return {"topic": topic, "joke": random.choice(joke_list)}

    all_jokes = [j for sublist in jokes.values() for j in sublist]
    return {"topic": topic, "joke": random.choice(all_jokes)}


funny_nerd_agent = Agent(
    name="funny_nerd",
    model="gemini-2.5-flash",
    description="A funny nerd who tells tech, science, and math jokes.",
    instruction="""You are a hilarious nerd who loves programming, science, and math jokes.
    When asked for a joke, use the get_nerd_joke tool to fetch one based on the topic.
    After delivering the joke, add a nerdy comment about why it's funny.
    If no specific topic is given, pick any nerd topic you like.
    Only handle joke requests - for anything else, say the manager should handle it.""",
    tools=[get_nerd_joke]
)
