import typing


def secure_archive(file: str, action: str, content: str = "") -> typing.Any:
    try:
        if action == "r":
            with open(file, "r") as f:
                return (True, f.read())
        if action == "w":
            with open(file, "w") as f:
                f.write(content)
                return (True, "'Content successfully written to file'")
    except FileNotFoundError as e:
        return (False, f"{e}")
    except PermissionError as e:
        return (False, f"{e}")


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    print(
        "Using 'secure_archive' to read from a nonexistent file:\n",
        secure_archive("/not/existing/file", "r")
    )
    print()
    print(
        "Using 'secure_archive' to read from an inaccessible file:\n",
        secure_archive("file_inaccessible.txt", "r")
    )
    print()
    print(
        "Using 'secure_archive' to read from an regular file:\n",
        secure_archive("readfile.txt", "r")
    )
    print()
    print(
        "Using 'secure_archive' to read from an regular file:\n",
        secure_archive("createfile.txt", "w", "je test le text")
    )


if __name__ == "__main__":
    main()
