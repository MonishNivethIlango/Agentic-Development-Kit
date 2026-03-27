"""
Example 10 - Sequential Agent: Lead Qualification Pipeline
Agents run one after another in strict order:
  Step 1: lead_validator   - Checks completeness and data quality, writes output_key="validation_status"
  Step 2: lead_scorer      - Scores 1-10 based on potential value, writes output_key="lead_score"
  Step 3: action_recommender - Reads both state keys, recommends next steps
"""
from google.adk.agents import SequentialAgent
from .sub_agents.lead_validator.agent import lead_validator_agent
from .sub_agents.lead_scorer.agent import lead_scorer_agent
from .sub_agents.action_recommender.agent import action_recommender_agent


root_agent = SequentialAgent(
    name="lead_qualification_agent",
    description="A pipeline that sequentially validates, scores, and recommends actions for sales leads.",
    sub_agents=[
        lead_validator_agent,       # Step 1: Is the lead data complete and valid?
        lead_scorer_agent,          # Step 2: How valuable is this lead? (1-10)
        action_recommender_agent    # Step 3: What should the sales team do next?
    ]
)
