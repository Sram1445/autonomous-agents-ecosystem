"""
test_connection.py
Verifies baseline connectivity between Microsoft AutoGen wrappers and your local Ollama host.
Using the modern AutoGen v0.4+ Asynchronous Agent API.
"""
import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage  # <-- CRITICAL: For modern message formatting
# Import your fully configured client object from config.py
from config import ollama_client, OLLAMA_MODEL

async def verify_pipeline_connectivity():
    print("\n--- Initializing Local Connectivity Sanity Check (v0.4+) ---")
    
    # 1. Declare a minimalist assistant agent bound directly to our centralized config client
    test_assistant = AssistantAgent(
        name="Connectivity_Test_Agent",
        model_client=ollama_client,
        system_message="You are a system verification utility. Respond explicitly with brief confirmations."
    )
    
    print(f"[SYSTEM] Dispatching test execution packet to model '{OLLAMA_MODEL}'...")
    
    # 2. Fire the context check using formalized message objects
    try:
        response = await test_assistant.on_messages(
            messages=[
                TextMessage(
                    content="System Diagnostic Request: Confirm you can process this payload cleanly.",
                    source="user"
                )
            ],
            cancellation_token=None
        )
        
        print("\n[SUCCESS] Connection verification completed. Summary of conversation trace:")
        print(f"Agent Response: {response.chat_message.content}\n")
        
    except Exception as e:
        print(f"\n❌ [FAILURE] Could not communicate with local model engine: {e}")
        print("Please check that your terminal running 'ollama run llama3' is active.")

if __name__ == "__main__":
    # AutoGen v0.4+ is fully asynchronous; it must be executed within an async loop
    asyncio.run(verify_pipeline_connectivity())