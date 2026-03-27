# Google Agentic Development Kit (ADK) - Crash Course Examples

A collection of 12 hands-on examples covering the core concepts of the **Google Agent Development Kit (ADK)** — from basic agents to multi-agent pipelines with callbacks, session state, and loop logic.

---

## Prerequisites

- Python 3.10+
- Google API Key (get one at [aistudio.google.com](https://aistudio.google.com))
- Install ADK:

```bash
pip install google-adk
```

---

## Setup (Each Example)

Every example has its own `.env.example` file. Before running, copy it and fill in your key:

```bash
cp <agent_folder>/.env.example <agent_folder>/.env
# Then edit .env and replace "your_google_api_key_here" with your actual key
```

---

## How to Run

Each example is run with `adk web` from the **example folder** (not from inside the agent folder):

```bash
cd example1_basic_agent
adk web
# Open http://localhost:8000 in your browser
```

> **Important:** Always `cd` into the example folder first (e.g. `example1_basic_agent`), then run `adk web`.

---

## Examples Overview

### Example 1 — Basic Agent
**Folder:** `example1_basic_agent/`  
A simple greeting agent. Demonstrates the minimal ADK agent structure: `name`, `model`, `description`, `instruction`.  
**Try:** "Hi, my name is Alex"

---

### Example 2 — Tools
**Folder:** `example2_tools/`  
An agent with 3 custom Python tools: `get_current_time`, `get_day_of_week`, `calculate`.  
**Try:** "What time is it?" / "What day is today?" / "What is 123 * 456?"

---

### Example 3 — LiteLLM (Multi-Provider)
**Folder:** `example3_litellm/`  
Uses LiteLLM to route to OpenRouter (GPT-4.1) instead of Gemini. Shows how to swap providers.  
**Extra setup:** Also needs `OPEN_ROUTER_API_KEY` in `.env`  
**Try:** "Tell me a dad joke"

---

### Example 4 — Structured Output
**Folder:** `example4_structured_output/`  
Forces the agent to respond with a Pydantic schema (`subject` + `body`). Useful for downstream processing.  
**Try:** "Write me a professional email about a project delay"

---

### Example 5 — Session State
**Folder:** `example5_session_state/`  
Stores user preferences in `session.state` across turns. The agent remembers your name, dietary preferences, etc.  
**Try:** "My name is Jordan, I'm vegetarian" → then "What do you know about me?"

---

### Example 6 — Persistent Storage
**Folder:** `example6_persistent_storage/`  
Uses `DatabaseSessionService` with SQLite to persist data across restarts. Run via `python main.py`.  
**Extra install:** `pip install aiosqlite`  
**Run with:** `python main.py` (interactive CLI)  
**Try:** Add a reminder → exit → restart → ask "What are my reminders?"

---

### Example 7 — Multi-Agent
**Folder:** `example7_multi_agent/`  
A `manager_agent` that coordinates 3 sub-agents: `stock_analyst`, `funny_nerd`, and `news_analyst` (via `AgentTool`).  
**Try:** "What's the latest news about Tesla?" / "Tell me a nerdy joke about physics"

---

### Example 8 — Stateful Multi-Agent
**Folder:** `example8_stateful_multi_agent/`  
A customer service agent with 4 sub-agents (`policy_agent`, `sales_agent`, `course_support_agent`, `order_agent`) sharing state.  
**Try:** "I'm John, I bought the Python course. I need help with my order."

---

### Example 9 — Callbacks
**Folder:** `example9_callbacks/`  
Demonstrates all 6 ADK callback types: `before_agent`, `after_agent`, `before_model`, `after_model`, `before_tool`, `after_tool`.  
**Try:**
- Send a message with "sucks" → blocked by `before_model`
- Ask "What is the capital of America?" → `before_tool` corrects to "United States"
- Any response with "problem" → `after_model` replaces with "challenge"

---

### Example 10 — Sequential Agent
**Folder:** `example10_sequential/`  
A 3-stage lead qualification pipeline: `lead_validator` → `lead_scorer` → `action_recommender`.  
**Try:** "Qualify this lead: Name=Sarah Chen, Email=sarah@techcorp.com, Company=TechCorp, Budget=75000"

---

### Example 11 — Parallel Agent
**Folder:** `example11_parallel/`  
3 agents run in parallel (`cpu_agent`, `memory_agent`, `disk_agent`), results merged by `system_report_synthesizer`.  
**Try:** "Check my system health"

---

### Example 12 — Loop Agent
**Folder:** `example12_loop/`  
Generates a LinkedIn post then loops through review → refine cycles (max 5) until it meets quality criteria.  
**Try:** "Write a LinkedIn post about the benefits of AI in software development"

---

## Project Structure

```
Agentic-Development-Kit/
├── example1_basic_agent/
│   ├── greeting_agent/
│   │   ├── agent.py
│   │   ├── __init__.py
│   │   └── .env.example
│   └── requirements.txt
├── example2_tools/
├── example3_litellm/
├── example4_structured_output/
├── example5_session_state/
├── example6_persistent_storage/
├── example7_multi_agent/
├── example8_stateful_multi_agent/
├── example9_callbacks/
├── example10_sequential/
├── example11_parallel/
└── example12_loop/
```

---

## Key Concepts Covered

| Concept | Example |
|---|---|
| Basic agent structure | 1 |
| Custom Python tools | 2 |
| Multi-provider via LiteLLM | 3 |
| Pydantic structured output | 4 |
| Session state (in-memory) | 5 |
| Persistent storage (SQLite) | 6 |
| Sub-agents & AgentTool | 7 |
| Shared state across agents | 8 |
| All 6 callback types | 9 |
| SequentialAgent pipeline | 10 |
| ParallelAgent | 11 |
| LoopAgent with exit condition | 12 |

---

## Notes

- Model used: `gemini-2.5-flash`
- Never commit your `.env` files — they contain your API key. Use `.env.example` as a template.
- ADK version tested: `1.28.0`
