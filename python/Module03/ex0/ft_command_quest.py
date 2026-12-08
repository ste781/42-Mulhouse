import sys


def main() -> None:
    print("=== Command Quest ===")
    name = sys.argv[0]
    print("Program name: " + name)
    i = 1
    while i < len(sys.argv):
        print(f"Argument {i}: {sys.argv[i]}")
        i += 1
    else:
        print("No arguments provided!")
    print(f"Total arguments: {i}\n")
    return


if __name__ == "__main__":
    main()
