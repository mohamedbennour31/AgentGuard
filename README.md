# 🛡️ AgentGuard

**A Security Framework for AI Agents**

AgentGuard is a Python-based security framework designed to protect AI agents from unauthorized tool execution, privilege escalation, prompt injection, and excessive requests.

It introduces a dedicated security layer between AI agents and the resources they can access, ensuring that every tool operation is validated, authorized, and monitored.

---

## 🚀 Features

- **Agent Authentication:** Server-controlled agent identity verification.
- **RBAC:** Role-Based Access Control.
- **ABAC:** Attribute-Based Access Control.
- **Least Privilege:** Restricts agents to explicitly authorized operations.
- **Secure File Sandbox:** Prevents unauthorized filesystem access and path traversal.
- **Prompt Injection Protection:** Detects suspicious instructions in external content.
- **Tool Validation:** Validates tool names, parameters, and request structures.
- **Rate Limiting:** Limits excessive requests per agent.
- **Audit Logging:** Records security decisions using SQLite.
- **Security Dashboard:** Visualizes security events and monitoring data through Streamlit.

---

## 🧰 Technology Stack

| Technology | Purpose |
| :--- | :--- |
| **Python 3.14** | Core development |
| **LangChain** | LLM integration and tools |
| **LangGraph** | AI agent workflow |
| **Ollama** | Local LLM execution |
| **Llama 3.1** | Language model |
| **SQLite** | Security audit storage |
| **Streamlit** | Security dashboard |
| **Pytest** | Automated testing |

---

## 🏗️ Architecture

```text
                       User
                         |
                         v
                  LangGraph AI Agent
                         |
                         v
                AgentGuard Security Layer
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
    Authentication  Tool Validation  Rate Limiting
          |              |              |
          +--------------+--------------+
                         |
                         v
                Authorization Layer
                    (RBAC / ABAC)
                         |
                         v
              Prompt Injection Protection
                         |
                         v
                  Authorized Tools
                         |
                +--------+--------+
                |                 |
                v                 v
           File Sandbox      Database Tool
                |                 |
                +--------+--------+
                         |
                         v
                 SQLite Audit Logger
                         |
                         v
              Streamlit Security Dashboard
```

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone [https://github.com/mohamedbennour31/AgentGuard.git](https://github.com/mohamedbennour31/AgentGuard.git)
cd AgentGuard
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Ollama
Install and configure Ollama, then download the required model:
```bash
ollama pull llama3.1
```
> **Note:** Ensure Ollama is running before launching the AI agent.

---

## 🧪 Running Tests

Run the complete automated test suite:
```bash
python -m pytest -v
```

**Testing results:** The final reported test run successfully passed **67 tests**, covering authentication, authorization, privilege escalation, prompt injection, sandbox security, tool validation, audit logging, and rate limiting.

---

## 🤖 Launch the AI Agent

```bash
python -m app.llm.langgraph_agent
```
*The application will request an AgentGuard API key before authenticating the agent.*

---

## 📊 Launch the Security Dashboard

```bash
streamlit run app/audit/dashboard.py
```

The dashboard provides visibility into:
- Total security events
- Allowed and blocked operations
- Agent activity
- Authorization decisions
- Recorded audit events

---

## 📁 Project Structure

```text
AgentGuard/
│
├── app/
│   ├── agent/
│   │   ├── agent.py
│   │   └── attack_simulator.py
│   │
│   ├── audit/
│   │   ├── dashboard.py
│   │   ├── logger.py
│   │   └── viewer.py
│   │
│   ├── database/
│   │
│   ├── evaluation/
│   │
│   ├── llm/
│   │   ├── langgraph_agent.py
│   │   └── test_ollama.py
│   │
│   ├── sandbox/
│   │   ├── file_sandbox.py
│   │   └── workspace/
│   │
│   ├── security/
│   │   ├── abac.py
│   │   ├── identity.py
│   │   ├── input_guard.py
│   │   ├── permissions.py
│   │   ├── policy_engine.py
│   │   ├── rate_limiter.py
│   │   └── tool_validator.py
│   │
│   └── tools/
│       ├── database_tool.py
│       └── file_tool.py
│
├── tests/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🎯 Project Objective

AgentGuard demonstrates how established cybersecurity principles can be applied to modern AI agent architectures.

The project focuses on introducing security controls between AI agents and the tools they use, reducing the risks associated with autonomous tool execution.

Its central principle is:
> *"AI agents should only access resources and execute operations that they are explicitly authorized to use."*

---

## 📌 Project Status

**Core security implementation and automated testing completed.**

The project includes authentication, access control, sandboxing, prompt injection detection, request validation, rate limiting, audit logging, and a security monitoring dashboard.

*Disclaimer: AgentGuard is an educational security prototype. It demonstrates practical defensive techniques but does not claim to eliminate all AI security vulnerabilities.*
