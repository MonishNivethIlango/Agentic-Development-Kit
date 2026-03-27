"""
Example 12 - Loop Agent inside Sequential Agent: LinkedIn Post Generator
Architecture:
  SequentialAgent (linkedin_post_generator)
    Step 1: initial_post_generator  (creates rough draft once, output_key="current_post")
    Step 2: LoopAgent - post_refinement_loop (max 5 iterations)
               - post_reviewer  (checks quality + length, calls exit_loop if approved,
                                  writes output_key="review_feedback")
               - post_refiner   (improves post based on feedback,
                                  overwrites output_key="current_post")
               (loop repeats until reviewer calls exit_loop or max_iterations hit)

State flow:
  current_post     <- written by initial_post_generator, overwritten by post_refiner each cycle
  review_feedback  <- written by post_reviewer each cycle
"""
from google.adk.agents import SequentialAgent, LoopAgent
from .sub_agents.initial_post_generator.agent import initial_post_generator_agent
from .sub_agents.post_reviewer.agent import post_reviewer_agent
from .sub_agents.post_refiner.agent import post_refiner_agent


# The loop: reviewer checks, refiner improves, repeat up to 5 times
refinement_loop = LoopAgent(
    name="post_refinement_loop",
    description="Iteratively reviews and refines the LinkedIn post until quality standards are met.",
    sub_agents=[
        post_reviewer_agent,   # Check length + quality; exit loop if approved
        post_refiner_agent     # Apply reviewer feedback to improve the post
    ],
    max_iterations=5
)

# The full pipeline: generate once, then refine in a loop
root_agent = SequentialAgent(
    name="linkedin_post_generator",
    description="Generates and iteratively refines a LinkedIn post until it meets quality requirements.",
    sub_agents=[
        initial_post_generator_agent,  # Step 1: Write a rough draft
        refinement_loop                # Step 2: Refine until approved or max iterations
    ]
)
