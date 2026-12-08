import sys


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    else:
        print(
            "=== Cyber Archives Recovery ===\n"
            f"Accessing file '{sys.argv[1]}'"
        )
        try:
            f = open(sys.argv[1], "r")
            print(f"---\n\n{f.read()}\n\n---")
            f.close()
            print(f"File '{sys.argv[1]}' closed.")
        except Exception as e:
            print(f"Error opening file '{sys.argv[1]}': {e}")


if __name__ == "__main__":
    main()
