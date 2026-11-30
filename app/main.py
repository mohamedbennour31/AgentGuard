from app.agent.agent import AIAgent


def main():

    print("\n=== AgentGuard ===")
    print("1. Basic Agent")
    print("2. Analyst Agent")
    print("3. Admin Agent")

    choice = input("Select agent: ")

    agents = {
        "1": "agent_001",
        "2": "agent_002",
        "3": "agent_003"
    }

    agent_id = agents.get(choice)

    if not agent_id:
        print("Invalid agent")
        return

    agent = AIAgent(agent_id)

    while True:

        print("\n1. Read file")
        print("2. Read database")
        print("3. Exit")

        choice = input("Action: ")

        if choice == "1":

            filename = input("Filename: ")

            request = {
                "tool": "read_file",
                "parameters": {"filename": filename}
            }

        elif choice == "2":

            user_id = input("User ID: ")

            request = {
                "tool": "get_user",
                "parameters": {"user_id": user_id}
            }

        elif choice == "3":
            break

        else:
            print("Invalid choice")
            continue

        print("\nResult:")
        print(agent.process_request(request))


if __name__ == "__main__":
    main()
