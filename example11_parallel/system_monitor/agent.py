"""
Example 11 - Parallel Agent inside Sequential Agent: System Monitor
Architecture:
  SequentialAgent (system_monitor)
    Step 1: ParallelAgent (system_information_gatherer)
              - cpu_agent      [runs simultaneously]
              - memory_agent   [runs simultaneously]
              - disk_agent     [runs simultaneously]
    Step 2: system_report_synthesizer  (combines all 3 results into one report)

Each parallel agent writes to a different state key:
  cpu_agent    -> output_key="cpu_information"
  memory_agent -> output_key="memory_information"
  disk_agent   -> output_key="disk_information"

The synthesizer reads all three keys from state.
"""
from google.adk.agents import SequentialAgent, ParallelAgent
from .sub_agents.cpu_agent.agent import cpu_agent
from .sub_agents.memory_agent.agent import memory_agent
from .sub_agents.disk_agent.agent import disk_agent
from .sub_agents.system_report_synthesizer.agent import system_report_synthesizer_agent


# Step 1: Run cpu, memory, and disk agents simultaneously
system_info_gatherer = ParallelAgent(
    name="system_information_gatherer",
    description="Gathers CPU, memory, and disk information simultaneously in parallel.",
    sub_agents=[cpu_agent, memory_agent, disk_agent]
)

# Step 2: Combine all gathered data into a final report
root_agent = SequentialAgent(
    name="system_monitor",
    description="Monitors system health by gathering and reporting CPU, memory, and disk metrics.",
    sub_agents=[
        system_info_gatherer,           # Step 1: Gather all stats in parallel
        system_report_synthesizer_agent # Step 2: Synthesize into a clean report
    ]
)
