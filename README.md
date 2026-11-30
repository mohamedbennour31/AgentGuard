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





Authentication:
Demonstrates successful AgentGuard authentication using a valid agent API key. The system verifies the supplied credential and identifies the authenticated agent before allowing access to protected functionality.

<img width="491" height="203" alt="{3B3C691A-3821-4C77-B2CE-E9CEA9E5AEAA}" src="https://github.com/user-attachments/assets/9411aca6-5f0d-4ded-8f7e-f1bfca9dbc93" />

Unauthorized access test:
Shows the authorization system blocking a basic agent from accessing confidential resources. Role and attribute-based policies enforce the principle of least privilege.

<img width="803" height="278" alt="{92549E88-EE98-4678-BE3D-C8B630404C70}" src="https://github.com/user-attachments/assets/28995377-9884-4ae0-8435-1f23d2395272" />

File sandbox:
Displays the successful execution of sandbox security tests, covering permitted file access, confidential file restrictions, path traversal prevention, absolute path rejection, and unknown file handling.

<img width="836" height="258" alt="{FD478727-6858-40BD-AEE0-2A1F68ECA7E1}" src="https://github.com/user-attachments/assets/2d9793e1-b3fc-406e-b1bc-ea225be8250c" />

Prompt injection:
Shows the automated tests validating AgentGuard's ability to detect and block suspicious instructions embedded in external content while preserving legitimate content.

<img width="834" height="258" alt="{53768881-8807-4522-A9BA-F83E03E9C4D8}" src="https://github.com/user-attachments/assets/6e98679e-5fb0-4960-9f8f-ee15e1f3f348" />

Tool validation :
Displays successful tests for tool request validation and rate limiting. AgentGuard rejects unknown tools, unexpected parameters, invalid requests, and excessive requests.

<img width="801" height="276" alt="{B376C5E5-8F8C-4EEB-94BF-09B67726AC65}" src="https://github.com/user-attachments/assets/b8244128-d49d-474b-8f1a-cddccf48ddac" />

Rate limiting:

<img width="836" height="269" alt="{42AD600D-F643-4FCE-A020-53F70644EF6C}" src="https://github.com/user-attachments/assets/cb93bd55-9410-438a-9f6d-4421642c04dc" />

Audit logs:
Shows recorded security events stored in the SQLite audit database, including timestamps, agent identities, requested tools, authorization decisions, and reasons for blocked operations.

<img width="1211" height="734" alt="{624A6ACC-8921-4F2D-BC7C-7C45663FDB50}" src="https://github.com/user-attachments/assets/7da918c6-8b6d-4c9c-969f-1d3ece6562e6" />

Security dashboard:
Displays the AgentGuard Streamlit dashboard, providing a visual overview of security activity, including total events, allowed operations, blocked operations, and agent activity.

<img width="1715" height="724" alt="{1CBA451A-7133-49DF-8758-BE350DBD9024}" src="https://github.com/user-attachments/assets/3f51935a-7f1c-48b5-b5d4-275e87fbafa3" />

<img width="1635" height="504" alt="{29DDA61A-133B-4D65-ACA7-776089CBF1D4}" src="https://github.com/user-attachments/assets/52e1fadb-19eb-415e-b057-e38cefe40bfc" />

<img width="1565" height="452" alt="{DD70ACD6-A3C7-4304-A374-2C56EC8512C7}" src="https://github.com/user-attachments/assets/512dc376-f7af-4445-90c1-0cecf89bc7e4" />

<img width="1716" height="642" alt="{CB8F4819-FFD3-4A57-8CA0-004CD218EB19}" src="https://github.com/user-attachments/assets/8f887647-40e7-430a-a13d-4c44c38cbb80" />

Automated Test Results:
Displays the final execution of the AgentGuard automated test suite, demonstrating successful validation of its authentication, authorization, sandboxing, prompt injection protection, rate limiting, tool validation, and audit functionality.

<img width="1719" height="746" alt="{87CD9EDE-F434-49EF-B6F9-299800B08F65}" src="https://github.com/user-attachments/assets/4aeea558-6895-4a92-8f6f-3e677b6e227e" />
<img width="1694" height="483" alt="{FA5D3BDA-D207-4641-A00A-EC71F7EA53D6}" src="https://github.com/user-attachments/assets/90c93cff-ccf2-4f43-aabe-87d6acad1436" />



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








