from personal_agent.agent import Agent


def main():
    agent = Agent()

    print("Personal Agent started.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break

        if not user_input:
            continue

        response = agent.handle(user_input)
        print(f"\nAgent: {response}\n")


if __name__ == "__main__":
    main()