from app.audit.logger import get_logs


def display_logs():

    logs = get_logs()

    print("\n=== AgentGuard Security Audit ===")

    for log in logs:

        print("\nEvent ID:", log[0])
        print("Timestamp:", log[1])
        print("Agent:", log[2])
        print("Tool:", log[3])
        print("Resource:", log[4])
        print("Decision:", log[5])
        print("Reason:", log[6])
