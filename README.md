### `README.md`

```markdown
# 🤖 Autonomous Multi-Agent AI Software Factory

A fully local, enterprise-grade multi-agent development ecosystem built with **Microsoft AutoGen v0.4+** and powered by **Ollama (Llama3)**. This project simulates a production software development lifecycle by coordinating five specialized agents that collectively parse requirements, author code, review quality, run tests, and prepare deployment artifacts.

---

## 🏗️ System Architecture & Workflow

The system follows a sequential orchestration model designed to keep iterations tight and converge quickly. It limits execution to a maximum of 2 full iterations (10 agent turns) to avoid runaway loops.

```text
[ User Prompt via Web UI ]
│
▼
Requirement_Agent    -> Parses vague intent into structural architecture markdown
│
▼
Coding_Agent         -> Generates or revises modular, production-grade Python code
│
▼
Review_Agent         -> Performs static analysis for security vulnerabilities & edge cases
│
▼
Test_Agent           -> Simulates runtime checks (outputs 'TESTS_PASSED' or tracebacks)
│
▼
Deployment_Agent     -> Extracts final code blocks & compiles the System Checklist
│
▼
Final Evaluation & Status Banners Rendered on Streamlit UI
```

---

## 📂 Project Structure

```text
autonomous_agents_ecosystem/
├── .venv/                  # Isolated Python 3.14 virtual environment
├── config.py               # AutoGen LLM client configuration and schema definitions
├── agents.py               # System prompts and initialization for the 5 core AI agents
├── pipeline.py             # Async GroupChat orchestration and iteration control
├── app.py                  # Streamlit web interface with live log streaming
├── test_connection.py      # Utility to verify Ollama connectivity
└── README.md               # Project documentation and setup guide
```

---

## 🛠️ Prerequisites & Setup

### 1. Run Ollama Locally

Ensure **Ollama** is installed and the `llama3` model is available locally:

```bash
ollama run llama3
```

### 2. Activate the Virtual Environment

From the project root:

```bash
cd /Users/sriramyatam/autonomous_agents_ecosystem
source .venv/bin/activate
```

### 3. Install Required Python Packages

```bash
pip install autogen-core autogen-ext autogen-agentchat streamlit redis flask
```

---

## 🚀 Run the Application

Start the Streamlit interface:

```bash
streamlit run app.py
```

Open your browser and go to:

👉 `http://localhost:8501`

Then:

1. Enter a requirement prompt.
2. Click **Generate Enterprise Codebase**.
3. Watch the live agent log updates.
4. Review the final status banner.

---

## ⚙️ Core Technical Notes

### AutoGen v0.4+ Type Validation

This project uses explicit `model_info` metadata to satisfy AutoGen’s structured capability requirements:

```python
model_info = {
    "family": "llama3",
    "vision": False,
    "function_calling": True,
    "json_output": True,
    "structured_output": True,
}
```

### Iteration Control

The orchestration layer enforces safe termination conditions in `pipeline.py`:

- `TextMentionTermination("System Deployment Checklist")` for normal completion
- `MaxMessageTermination(max_messages=10)` to prevent infinite retries

---

## 🧠 What This Project Does

This repository demonstrates a local multi-agent development pipeline where each agent has a dedicated software lifecycle role:

- Requirement parsing
- Code generation
- Security and quality review
- Runtime simulation testing
- Final deployment preparation

The result is a compact framework for generating and validating code in a guided, repeatable workflow.
