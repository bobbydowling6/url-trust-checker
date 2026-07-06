from .checker import URLChecker, format_result

QUIT_COMMANDS = {"quit", "exit", "q"}


def run_interactive(checker: URLChecker | None = None) -> None:
    checker = checker or URLChecker()
    print("URL Trust Checker — interactive mode")
    print("Enter a URL to check, or type 'quit' to exit.\n")

    while True:
        try:
            raw_url = input("URL> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not raw_url:
            continue

        if raw_url.lower() in QUIT_COMMANDS:
            break

        result = checker.learn_domain(raw_url)
        print(format_result(result))
        if result.get("persisted_to"):
            print(f"Saved domain to {result['persisted_to']}.")
        print()
