from llm import generate_response


def main():

    print("Welcome to EvoMind AI")
    print("Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if not user_input:
            continue

        try:
            response = generate_response(user_input)
            print(f"\nEvoMind: {response}\n")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()