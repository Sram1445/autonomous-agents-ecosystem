"""
test_agents_pipeline.py
Verifies isolated multi-agent communication flows under the AutoGen v0.4+ async framework.
"""
import asyncio
from autogen_agentchat.messages import TextMessage
from agents import requirement_agent, coding_agent

async def test_agent_handoff():
    print("\n--- Testing Agent Pipeline Integration ---")
    
    # 1. Simulate a request payload coming from a user
    user_request = "Build a local markdown file parser that counts word frequencies and filters out common stop words."
    
    print(f"[USER -> REQ_AGENT]: {user_request}\n")
    
    # 2. Trigger the Requirement Agent to parse user intent
    req_response = await requirement_agent.on_messages(
        messages=[TextMessage(content=user_request, source="user")],
        cancellation_token=None
    )
    
    architectural_specs = req_response.chat_message.content
    print("====================================================")
    print(f"📄 REQUIREMENT AGENT OUTPUT:\n{architectural_specs}\n")
    print("====================================================")
    
    # 3. Pass the requirements forward dynamically to the Coding Agent
    print("[REQ_AGENT -> CODING_AGENT]: Processing specifications...\n")
    code_response = await coding_agent.on_messages(
        messages=[TextMessage(content=architectural_specs, source="Requirement_Agent")],
        cancellation_token=None
    )
    
    print("💻 CODING AGENT OUTPUT:\n")
    print(code_response.chat_message.content)
    print("====================================================")

if __name__ == "__main__":
    # Run the async pipeline check
    asyncio.run(test_agent_handoff())