import os
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.models.ollama import OllamaChatCompletionClient

# 1. Define your model name
OLLAMA_MODEL = "llama3"  

# 2. Add the required ModelInfo dictionary structure matching v0.4.7+ strict validation
ollama_client = OllamaChatCompletionClient(
    model = "llama3"
)

LOCAL_MODEL_CLIENT = OpenAIChatCompletionClient(
    model=OLLAMA_MODEL,
    base_url="http://localhost:11434/v1",  # Your local Ollama endpoint
    api_key="placeholder",                  # Required by the OpenAI client structure
    model_info={
        "family": "llama3",                 # satisfies the v0.4.7+ family constraint
        "vision": False,                    # explicitly define capability 
        "function_calling": True,           # allows local model tool usage
        "json_output": True,                # strictly enforces structured output capability
        "structured_output": True,          # <-- CRITICAL: Resolves the UserWarning
    }
)

print(f"[CONFIG INIT] Modern AutoGen v0.4 client targeting '{OLLAMA_MODEL}' instantiated.")