def test_temperature(number: int) -> int | None:
    if number > 40:
        return 1
    elif number < 0:
        return 2
    elif number >= 0 and number <= 40:
        return 0
    return None


def input_temperature(temp_str: str) -> int | None:
    print(f"input data is '{temp_str}'")
    try:
        temp = int(temp_str)
        if test_temperature(temp) == 0:
            print(f"Temperature is now {temp}°C")
            return temp
        elif test_temperature(temp) == 1:
            raise Exception(f"{temp}°C is too hot for plants (max 40°C)")
        elif test_temperature(temp) == 2:
            raise Exception(f"{temp}°C is too cold for plants (min 0°C)")
        else:
            return 0
    except Exception as e:
        return print(f"Caught input_temperature error: {e}")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    input_temperature("25")
    print()
    input_temperature("abc")
    print()
    input_temperature("100")
    print()
    input_temperature("-50")
    print("\nAll tests completed - program didn't crash!")
