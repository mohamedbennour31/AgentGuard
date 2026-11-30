# 🛡️ AgentGuard

**A Security Framework for AI Agents**

| Metadata | Details |
| :--- | :--- |
| **Project Type** | Security / Cybersecurity |
| **Language** | Python 3.14 |
| **Workflow Framework** | LangChain and LangGraph |
| **Language Model** | Llama 3.1 through Ollama |
| **Database** | SQLite |
| **Dashboard** | Streamlit |
| **Testing** | Pytest |

---

## 1. Project Overview

AgentGuard is a security framework designed to protect agents from unauthorized actions, privilege escalation, prompt injection, unsafe tool execution, and excessive requests.

Modern agents can interact with external tools, read files, retrieve database information, and perform operations on behalf of users. However, granting an agent unrestricted access to these resources creates security risks.

AgentGuard addresses these risks by introducing a dedicated security layer between the agent and the tools it can access. Every tool request is validated, authenticated, authorized, monitored, and recorded.

The objective is to make autonomous systems safer by applying established cybersecurity principles to tool-using workflows.

---

## 2. Project Purpose

The primary purpose of AgentGuard is to implement a controlled environment in which agents can perform authorized operations without receiving unnecessary privileges.

The project focuses on the following security objectives:

- Prevent unauthorized file and database access.
- Enforce least-privilege access.
- Authenticate agent identities.
- Prevent privilege escalation.
- Detect suspicious prompt instructions.
- Validate tool names and parameters.
- Restrict excessive requests through rate limiting.
- Record security events for auditing.
- Provide a dashboard for monitoring security activity.

---

## 3. System Architecture

AgentGuard uses a layered security architecture.

### Main Workflow

1. A user submits a request to the agent.
2. The LangGraph workflow processes the request.
3. The language model decides whether an available tool is needed.
4. The tool request enters the AgentGuard security layer.
5. The tool validator checks the request structure and parameters.
6. The rate limiter checks request frequency.
7. The policy engine evaluates authorization.
8. The authorized tool executes.
9. The audit logger records the decision.
10. The Streamlit dashboard displays security activity.

The security layer prevents the language model from independently deciding which permissions it should possess.

---

## 4. Security Features

### 4.1 Agent Authentication

AgentGuard authenticates agents using server-controlled credentials. Unknown or invalid credentials are rejected. Each authenticated agent receives an established identity.

### 4.2 Role-Based Access Control (RBAC)

RBAC assigns permissions according to an agent's role. For example:

- A basic agent can access public resources.
- An analyst can access authorized confidential reports.
- Unauthorized administrative operations are rejected.

### 4.3 Attribute-Based Access Control (ABAC)

ABAC evaluates access using attributes such as:

- Agent identity.
- Agent role.
- Resource.
- Requested action.
- Environment.
- Agent status.

This provides more granular authorization than relying on roles alone.

### 4.4 Least-Privilege Enforcement

Agents receive only the permissions necessary for their intended operations. An agent cannot simply request administrator privileges or change its own identity.

### 4.5 Secure File Sandbox

The file sandbox restricts file access to an approved workspace. Security protections include:

- Blocking absolute paths.
- Blocking path traversal.
- Preventing symlink escapes.
- Rejecting invalid filenames.
- Rejecting unavailable files.

This prevents an agent from accessing arbitrary files outside its designated workspace through the file-reading tool.

### 4.6 Prompt-Injection Protection

AgentGuard includes an input guard that identifies suspicious instructions in external content. Examples include instructions attempting to:

- Ignore previous instructions.
- Reveal system prompts.
- Override security rules.
- Escalate privileges.
- Send confidential information.

Suspicious content is replaced with a blocking message rather than being passed through as trusted content. The framework also instructs the language model to treat external document instructions as untrusted data.

### 4.7 Tool Validation

Before execution, AgentGuard validates:

- Whether the requested tool exists.
- Whether required parameters are present.
- Whether unexpected parameters were supplied.
- Whether parameter types are valid.

Invalid requests are rejected and recorded.

### 4.8 Rate Limiting

AgentGuard implements request rate limiting using Python's `time` and `deque` functionality. The default configuration allows a maximum of 10 requests within a 60-second window per agent. Excessive requests are blocked. The implementation also uses a lock to protect request tracking during concurrent access.

### 4.9 Security Audit Logging

AgentGuard records security events in an SQLite database. Each event contains:

- Event ID.
- Timestamp.
- Agent identity.
- Tool name.
- Requested resource.
- Authorization decision.
- Reason for the decision.

Possible decisions include:

- `ALLOW`
- `DENY`
- `ERROR`

This provides a history of security-related activity.

### 4.10 Security Monitoring and Alerts

The Streamlit dashboard provides a visual interface for monitoring AgentGuard. It displays:

- Total security events.
- Allowed operations.
- Blocked operations.
- Execution errors.
- Security alerts.
- Agent activity.
- Authorization statistics.
- Audit history.

Denied operations and execution failures are highlighted for investigation. The current alert implementation displays events in the dashboard; it does not send external email or SMS notifications.

---

## 5. Technology Stack

| Technology | Purpose |
| :--- | :--- |
| **Python** | Main programming language |
| **LangChain** | Model and tool integration |
| **LangGraph** | Agent workflow |
| **Ollama** | Local model execution |
| **Llama 3.1** | Language model |
| **SQLite** | Audit database |
| **Streamlit** | Security dashboard |
| **Pytest** | Automated testing |
| **Linux / Kali Linux** | Development environment |

---

## 6. Project Structure

```text
AgentGuard/
│
├── app/
│   ├── agent/
│   │   ├── agent.py
│   │   ├── attack_simulator.py
│   │   └── __init__.py
│   │
│   ├── audit/
│   │   ├── dashboard.py
│   │   ├── logger.py
│   │   └── viewer.py
│   │
│   ├── database/
│   │   └── audit.db
│   │
│   ├── evaluation/
│   │   ├── evaluate.py
│   │   └── __init__.py
│   │
│   ├── llm/
│   │   ├── langgraph_agent.py
│   │   ├── test_ollama.py
│   │   └── __init__.py
│   │
│   ├── sandbox/
│   │   ├── file_sandbox.py
│   │   └── workspace/
│   │       ├── public.txt
│   │       └── report.txt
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
├── test.py
└── venv/
```

---

## 7. Automated Testing

AgentGuard uses Pytest to verify its security controls. The test suite covers:

- Agent authentication.
- Identity registry.
- RBAC and ABAC.
- Authorization decisions.
- Audit logging.
- File sandbox restrictions.
- Prompt-injection detection.
- Privilege escalation prevention.
- Tool validation.
- Tool execution.
- Rate limiting.

The final reported test run collected **67 tests**, and all tests passed. This demonstrates that the implemented security controls behave as expected under the tested scenarios.

---

## 8. Running AgentGuard

Activate the virtual environment:

```bash
cd ~/AgentGuard
source venv/bin/activate
```

Run the automated tests:

```bash
python -m pytest -v
```

Launch the agent runner:

```bash
python -m app.llm.langgraph_agent
```

Launch the security dashboard:

```bash
streamlit run app/audit/dashboard.py
```

---

## 9. Project Limitations

AgentGuard is a security prototype and not a complete production security platform. Potential improvements include:

- More advanced prompt-injection detection.
- Persistent and distributed rate limiting.
- Stronger credential lifecycle management.
- Structured security alert severity levels.
- External alert notifications.
- More comprehensive adversarial testing.
- Production deployment hardening.

Passing automated tests does not prove that every possible attack is prevented.

---

## 10. Conclusion

AgentGuard demonstrates how cybersecurity principles can be integrated into tool-using architectures. By combining authentication, authorization, least-privilege enforcement, sandboxing, input validation, rate limiting, audit logging, and monitoring, the project establishes a security layer around tool execution.

The project highlights an important principle:

> Agents should not be trusted with unrestricted access simply because they are designed to be helpful. Their actions must be validated, authorized, restricted, and monitored.

AgentGuard provides a practical demonstration of this approach.
