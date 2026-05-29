"""
pipeline.py
Orchestrates the 5-agent team with a strict 2-iteration ceiling fallback.
Returns execution state history to caller.
"""
import asyncio
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination, MaxMessageTermination
from autogen_agentchat.ui import Console
from agents import (
    requirement_agent, 
    coding_agent, 
    review_agent, 
    test_agent, 
    deployment_agent
)

async def run_autonomous_pipeline(user_prompt: str):
    # 1. Define conditions: Stop normally if checklist is hit, or after 10 messages max (2 cycles)
    success_condition = TextMentionTermination("System Deployment Checklist")
    max_turns_condition = MaxMessageTermination(max_messages=10)
    combined_termination = success_condition | max_turns_condition
    
    # 2. Build the structural team
    agent_team = RoundRobinGroupChat(
        participants=[
            requirement_agent, 
            coding_agent, 
            review_agent, 
            test_agent, 
            deployment_agent
        ],
        termination_condition=combined_termination
    )
    
    print(f"[PIPELINE RUN] Initializing pipeline with prompt: {user_prompt}\n")
    
    # 3. Run the stream (this still logs to terminal for background monitoring)
    task_state = await Console(agent_team.run_stream(task=user_prompt))
    
    # 4. Return the historical execution state so app.py can display it on the website
    return task_state