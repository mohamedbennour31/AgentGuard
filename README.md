🛡️ AgentGuard
A Security Framework for AI Agents

AgentGuard is a Python-based security framework designed to protect AI agents from unauthorized tool execution, privilege escalation, prompt injection, and excessive requests.

It introduces a dedicated security layer between AI agents and the resources they can access.
Features

    Agent Authentication: Server-controlled agent identity verification.
    RBAC: Role-Based Access Control.
    ABAC: Attribute-Based Access Control.
    Least Privilege: Restricts agents to authorized operations.
    Secure File Sandbox: Prevents unauthorized filesystem access and path traversal.
    Prompt Injection Protection: Detects suspicious instructions in external content.
    Tool Validation: Validates tool names and parameters.
    Rate Limiting: Limits excessive requests per agent.
    Audit Logging: Records security decisions using SQLite.
    Security Dashboard: Visualizes events and alerts through Streamlit.

Technology Stack

    Python 3.14
    LangChain
    LangGraph
    Ollama
    Llama 3.1
    SQLite
    Streamlit
    Pytest

Architecture
text

User
 |
 v
LangGraph AI Agent
 |
 v
AgentGuard Security Layer
 |
 +-- Authentication
 |
 +-- Tool Validation
 |
 +-- Rate Limiting
 |
 +-- Authorization (RBAC / ABAC)
 |
 +-- Prompt Injection Protection
 |
 v
Authorized Tools
 |
 +-- File Sandbox
 |
 +-- Database Tool
 |
 v
SQLite Audit Logger
 |
 v
Streamlit Security Dashboard

Installation

Clone the repository:
bash

git clone https://github.com/mohamedbennour31/AgentGuard.git
cd AgentGuard

Create and activate a virtual environment:
bash

python -m venv venv
source venv/bin/activate

Install dependencies:
bash

pip install -r requirements.txt

Configure your Ollama installation and required local model before launching the AI agent.
Run the Tests
bash

python -m pytest -v

The development test suite has successfully collected and passed 67 tests in the final reported run.
Launch the AI Agent
bash

python -m app.llm.langgraph_agent

Launch the Security Dashboard
bash

streamlit run app/audit/dashboard.py

Project Structure
text

AgentGuard/
├── app/
│   ├── agent/
│   ├── audit/
│   ├── database/
│   ├── evaluation/
│   ├── llm/
│   ├── sandbox/
│   ├── security/
│   └── tools/
├── tests/
├── README.md
├── requirements.txt
└── .gitignore

Project Objective

AgentGuard demonstrates how cybersecurity principles can be applied to AI agent architectures.

Its central principle is:

AI agents should only access resources and execute operations that they are explicitly authorized to use.
Project Status

Core security implementation and automated testing completed.

This project is a security prototype and does not claim to eliminate all AI security vulnerabilities.
