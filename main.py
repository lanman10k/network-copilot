from intent import parse_intent
from dispatcher import execute


def main():

    print("\nNetwork Copilot Started")
    print("Type 'quit' to exit\n")

    while True:

        user_input = input(">>> ")

        # Ignore blank lines
        if not user_input.strip():
            continue

        user_input = user_input.strip()

        if user_input.lower() in ["quit", "exit"]:

            print("Goodbye")
            break

        try:

            intent = parse_intent(user_input)

            print(f"\nParsed Intent: {intent}")

            result = execute(intent)

            print("\nResult:\n")
            print(result)

        except Exception as e:

            print(f"\nERROR: {e}")


if __name__ == "__main__":
    main()
    