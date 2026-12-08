def input_temperature(temp_str: str) -> int | None:
    print(f"input data is '{temp_str}'")
    try:
        temp = int(temp_str)
        print(f"Température is now {temp_str}°C")
        return temp
    except Exception as e:
        print(
            f"Caught input_temperature error: {e}"
        )
        return None


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")
    input_temperature("25")
    print()
    input_temperature("abc")
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
