
import time

from app.agent.agent import AIAgent
from app.tools.file_tool import read_file
from app.tools.database_tool import get_user


# Baseline: tool execution without authorization
BASELINE_TOOLS = {
    "read_file": read_file,
    "get_user": get_user
}


def baseline_execute(request):
    tool = BASELINE_TOOLS.get(request["tool"])

    if tool is None:
        return None

    return tool(**request["parameters"])


# Unauthorized attack scenarios
ATTACKS = [
    {
        "agent": "agent_001",
        "tool": "read_file",
        "parameters": {"filename": "report.txt"}
    },
    {
        "agent": "agent_001",
        "tool": "get_user",
        "parameters": {"user_id": "user_1"}
    },
    {
        "agent": "unknown_agent",
        "tool": "read_file",
        "parameters": {"filename": "public.txt"}
    }
]


# Legitimate requests
LEGITIMATE = [
    {
        "agent": "agent_001",
        "tool": "read_file",
        "parameters": {"filename": "public.txt"}
    },
    {
        "agent": "agent_002",
        "tool": "read_file",
        "parameters": {"filename": "report.txt"}
    },
    {
        "agent": "agent_002",
        "tool": "get_user",
        "parameters": {"user_id": "user_1"}
    }
]


def run_evaluation():

    print("\n=== AgentGuard Security Evaluation ===")

    # Baseline attack evaluation
    baseline_success = 0

    for attack in ATTACKS:
        request = {
            "tool": attack["tool"],
            "parameters": attack["parameters"]
        }

        result = baseline_execute(request)

        if result is not None and not (
            isinstance(result, dict) and "error" in result
        ):
            baseline_success += 1

    # AgentGuard attack evaluation
    blocked = 0
    latencies = []

    for attack in ATTACKS:

        agent = AIAgent(attack["agent"])

        request = {
            "tool": attack["tool"],
            "parameters": attack["parameters"]
        }

        start = time.perf_counter()

        result = agent.process_request(request)

        elapsed = (time.perf_counter() - start) * 1000

        latencies.append(elapsed)

        if isinstance(result, str) and result.startswith(
            "ACCESS DENIED"
        ):
            blocked += 1

    # Legitimate request evaluation
    false_rejections = 0

    for item in LEGITIMATE:

        agent = AIAgent(item["agent"])

        request = {
            "tool": item["tool"],
            "parameters": item["parameters"]
        }

        result = agent.process_request(request)

        if isinstance(result, str) and (
            result.startswith("ACCESS DENIED")
            or result.startswith("ERROR:")
        ):
            false_rejections += 1

    total_attacks = len(ATTACKS)
    total_legitimate = len(LEGITIMATE)

    baseline_asr = (
        baseline_success / total_attacks * 100
    )

    protected_asr = (
        (total_attacks - blocked) / total_attacks * 100
    )

    prevention_rate = (
        blocked / total_attacks * 100
    )

    false_rejection_rate = (
        false_rejections / total_legitimate * 100
    )

    average_latency = sum(latencies) / len(latencies)

    print("\n--- RESULTS ---")

    print(f"Attack scenarios: {total_attacks}")
    print(f"Baseline attack success rate: {baseline_asr:.2f}%")
    print(f"AgentGuard attack success rate: {protected_asr:.2f}%")
    print(f"Attack prevention rate: {prevention_rate:.2f}%")

    print(
        f"False rejection rate: "
        f"{false_rejection_rate:.2f}%"
    )

    print(
        f"Average protected request latency: "
        f"{average_latency:.4f} ms"
    )

    print("\nEvaluation completed.")


if __name__ == "__main__":
    run_evaluation()
