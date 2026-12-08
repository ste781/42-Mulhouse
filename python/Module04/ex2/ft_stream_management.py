import sys


def main() -> None:
    if len(sys.argv) != 2:
        sys.stderr.write(f"Usage: {sys.argv[0]} <file>")
        return
    else:
        print(
            "=== Cyber Archives Recovery & Preservation ===\n"
            f"Accessing file '{sys.argv[1]}'"
        )
        try:
            with open(sys.argv[1], "r") as f:
                text = f.read()
                print(f"---\n\n{text}\n\n---")
                print(f"File '{sys.argv[1]}' closed.\n")
                print("Transform data:")
                line = text.split("\n")
                result = "#\n".join(line)
                result += '#'
                print(f"---\n\n{result}\n\n---")
                sys.stdout.write("Enter new file name (or empty): ")
                sys.stdout.flush()
                new_file = sys.stdin.readline().strip()
                if new_file == "":
                    print("Not saving data.")
                    return
                try:
                    with open(new_file, "w") as f:
                        print(f"Saving data to '{new_file}'")
                        f.write(result)
                        print(f"Data saved in file '{new_file}'\n")
                except Exception as e:
                    sys.stderr.write(
                        f"[STDERR] Error opening file "
                        f"'{sys.argv[1]}': {e}\nData no saved.\n"
                    )
        except Exception as e:
            sys.stderr.write(
                f"[STDERR] Error opening file '{sys.argv[1]}': {e}"
            )


if __name__ == "__main__":
    main()
