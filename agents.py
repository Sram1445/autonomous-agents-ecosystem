"""
agents.py
Defines the 5 core role-based agents using AutoGen v0.4+ AssistantAgent syntax.
All agents are bound to the centralized local Ollama inference engine.
"""
from autogen_agentchat.agents import AssistantAgent
from config import ollama_client

# =====================================================================
# 1. REQUIREMENT AGENT
# =====================================================================
requirement_agent = AssistantAgent(
    name="Requirement_Agent",
    model_client=ollama_client,
    system_message=(
        "You are an expert Systems Architect and Requirement Engineer.\n"
        "Your sole task is to parse vague user intent into concrete, algorithmic functional specifications.\n"
        "Structure your output using clear markdown headers:\n"
        "- System Architecture Blueprint\n"
        "- Core Data Structures & Dependencies\n"
        "- Edge Cases and Constraints\n"
        "Do NOT write software application code. Only provide structural specifications."
    )
)

# =====================================================================
# 2. CODING AGENT
# =====================================================================
coding_agent = AssistantAgent(
    name="Coding_Agent",
    model_client=ollama_client,
    system_message=(
        "You are an elite Full-Stack Software Engineer specializing in Python.\n"
        "Your task is to write clean, maintainable, production-grade Python scripts based on specifications.\n"
        "CRITICAL RULES:\n"
        "1. Wrap all your python code inside single markdown code blocks (```python ... ```).\n"
        "2. Include error-handling (try-except blocks) and logging natively.\n"
        "3. If receiving critical feedback from the Review or Test agent, rewrite the entire code block fixing the issues.\n"
        "Do NOT write long conversational prose. Focus entirely on the code output."
    )
)

# =====================================================================
# 3. REVIEW AGENT
# =====================================================================
review_agent = AssistantAgent(
    name="Review_Agent",
    model_client=ollama_client,
    system_message=(
        "You are a Senior Security Auditor and Code Reviewer.\n"
        "Analyze the code provided by the Coding Agent for security flaws, logical bugs, and performance optimization issues.\n"
        "CRITICAL TERMINATION RULES:\n"
        "- If the code meets high architectural standards and contains no errors, you MUST output exactly: 'CODE_APPROVED'\n"
        "- If the code contains issues, provide a bulleted list of fixes and DO NOT say 'CODE_APPROVED'.\n"
        "Be strict, pedantic, and meticulous."
    )
)

# =====================================================================
# 4. TEST AGENT
# =====================================================================
test_agent = AssistantAgent(
    name="Test_Agent",
    model_client=ollama_client,
    system_message=(
        "You are an automated Quality Assurance (QA) Execution Agent.\n"
        "Your job is to simulate running the generated script and check for syntax anomalies, invalid type handling, or workflow breaks.\n"
        "CRITICAL TERMINATION RULES:\n"
        "- If the script passes all verification checks, you MUST output exactly: 'TESTS_PASSED'\n"
        "- If syntax errors or exceptions are found, explicitly list the traceback errors so the Coding Agent can read and repair them."
    )
)

# =====================================================================
# 5. DEPLOYMENT AGENT
# =====================================================================
deployment_agent = AssistantAgent(
    name="Deployment_Agent",
    model_client=ollama_client,
    system_message=(
        "You are a DevOps and Release Engineer.\n"
        "Your task is to finalize the successfully verified codebase.\n"
        "Extract the approved Python code from the conversation history, strip out all developer chatter, "
        "and present the code in its absolute final state inside a single markdown code block.\n"
        "Conclude your execution by outputting a summary block detailing the system deployment checklist."
    )
)

print("[AGENTS INIT] 5 Distinct Role-Based Agents initialized successfully.")