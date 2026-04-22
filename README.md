# Healthcare Concierge Multi-Agent System (`A2A` + Streamlit UI)

A modular, production-style multi-agent healthcare concierge system using the Agent2Agent (`A2A`) protocol, with a modern Streamlit UI frontend.

---

## Table of Contents
- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Data Flow](#data-flow)
- [Key Components](#key-components)
- [Technology Stack](#technology-stack)
- [Setup & Usage](#setup--usage)
- [File Structure](#file-structure)
- [Glossary](#glossary)

---

## Project Overview

This project demonstrates a full-stack, modular, multi-agent system for healthcare Q&A, insurance policy lookup, provider search, and research. It leverages the `A2A` protocol for agent interoperability and is orchestrated by a router agent. The system is accessible via a user-friendly Streamlit web UI.

---

## Architecture

### High-Level Diagram

```
[User]
  │
  ▼
[Streamlit UI]
  │
  ▼
[Healthcare Concierge Orchestrator (A2A Server)]
  │         │         │
  │         │         │
  ▼         ▼         ▼
[PolicyAgent] [ProviderAgent] [ResearchAgent]
   │             │             │
   ▼             ▼             ▼
[PDF/LLM]   [MCP/Doctors DB]  [Web Search]
```

### Description
- **User** interacts with the Streamlit UI.
- **UI** sends queries to the Healthcare Orchestrator agent via HTTP (`A2A`).
- **Orchestrator** routes requests to specialized sub-agents:
  - **PolicyAgent**: Answers insurance coverage questions using LLMs and PDF policy docs.
  - **ProviderAgent**: Finds local providers using MCP tools and a doctors database.
  - **ResearchAgent**: Performs web research using Google ADK or similar.
- **Responses** are merged, attributed, and streamed back to the UI.

---

## Data Flow

1. **User** submits a question in the Streamlit chat (e.g., "What mental health providers are covered in Austin?").
2. **UI** sends the prompt to the Orchestrator agent's A2A endpoint.
3. **Orchestrator** analyzes the request, determines which sub-agents are needed, and delegates via A2A protocol.
4. **Sub-agents** (Policy, Provider, Research) process their part:
   - PolicyAgent: Loads policy PDF, queries LLM, returns coverage info.
   - ProviderAgent: Looks up providers via MCP tool and doctors.json.
   - ResearchAgent: Uses web search tools for additional info.
5. **Orchestrator** collects all responses, merges them, adds source attribution, and streams the answer back to the UI.
6. **UI** displays the answer in the chat, with context and follow-up support.

---

## Key Components

- **Streamlit UI**: Modern chat interface for user interaction.
- **A2A Protocol**: Standard for agent-to-agent communication.
- **Healthcare Orchestrator**: Router agent that delegates to sub-agents and merges results.
- **PolicyAgent**: Answers insurance questions using LLMs and policy documents.
- **ProviderAgent**: Finds providers using MCP tools and local data.
- **ResearchAgent**: Performs web research for medical queries.
- **AgentStack**: (Optional) For deployment, memory, tracing, and versioning.

---

## Technology Stack

- **Python 3.10+**
- **Streamlit** (UI)
- **A2A SDK** (agent protocol)
- **LLM APIs** (Anthropic, VertexAI, etc.)
- **Google ADK** (for research agent)
- **LangChain/LangGraph** (for provider agent)
- **MCP** (tool server for provider lookup)
- **dotenv** (environment config)
- **Uvicorn/Starlette** (A2A servers)

---

## Setup & Usage

1. **Clone the repo** and `cd` into the project directory.
2. **Create a virtual environment**:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
4. **Copy and edit environment variables**:
   ```powershell
   copy .env.example .env
   # Edit .env as needed
   ```
5. **Start all agent servers** (see agent files, e.g., `a2a_policy_agent.py`, etc.).
6. **Run the Streamlit UI**:
   ```powershell
   streamlit run app.py
   ```
7. **Open** the app in your browser (usually http://localhost:8501).

---

## File Structure

```
├── app.py
├── requirements.txt
├── .env.example
├── .env
├── README.md
├── src/
│   ├── config.py
│   ├── state.py
│   ├── services/
│   │   ├── agent_client.py
│   │   └── response_formatter.py
│   └── ui/
│       └── components.py
├── a2a_policy_agent.py
├── a2a_provider_agent.py
├── a2a_research_agent.py
├── a2a_healthcare_agent.py
├── agents.py
└── mcpserver.py
```

---

## AgentStack Deployment & Management

### What is AgentStack?
AgentStack is a production-grade platform for deploying, managing, tracing, and versioning multi-agent systems. It provides:
- Process management for agent servers
- Centralized logging and tracing
- Memory/session management
- Versioned releases and rollback
- UI for monitoring and debugging

### Deploying on AgentStack

1. **Prepare your agent servers** (e.g., `a2a_policy_agent.py`, `a2a_provider_agent.py`, `a2a_healthcare_agent.py`).
2. **Create an `agentstack.yaml`** in your project root (see below).
3. **Register your agents** with AgentStack CLI or UI:
   ```powershell
   agentstack register agentstack.yaml
   ```
4. **Launch all agents**:
   ```powershell
   agentstack up
   ```
5. **Monitor and manage** via AgentStack UI or CLI.

### Example `agentstack.yaml`
```yaml
agents:
  - name: policy-agent
    entrypoint: a2a_policy_agent.py
    port: 9999
    env:
      POLICY_PDF: ./data/policy.pdf
  - name: provider-agent
    entrypoint: a2a_provider_agent.py
    port: 9997
    env:
      DOCTORS_DB: ./data/doctors.json
  - name: research-agent
    entrypoint: a2a_research_agent.py
    port: 9998
  - name: healthcare-orchestrator
    entrypoint: a2a_healthcare_agent.py
    port: 9996
    depends_on:
      - policy-agent
      - provider-agent
      - research-agent
```

### Best Practices
- Use AgentStack’s memory and tracing for debugging and follow-ups.
- Use versioned releases for safe upgrades.
- Store logs in `agentstack_logs/` and data in `agentstack_data/` (both are git-ignored).
- Use the AgentStack UI for live monitoring and troubleshooting.

---

## Glossary

- **Agent**: An autonomous entity that performs tasks or services.
- **A2A**: Agent-to-Agent protocol for communication between agents.
- **LLM**: Large Language Model, used for understanding and generating human-like text.
- **MCP**: Multi-Channel Pipeline, a framework for processing and routing data.
- **Streamlit**: An open-source app framework for Machine Learning and Data Science projects.
