def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        number = int("abc")
    elif operation_number == 1:
        number = 10
        number % 0
    elif operation_number == 2:
        open("/non/existent/file", "r")
    elif operation_number == 3:
        "jean" + 2
    else:
        return


def test_error_types() -> None:
    for i in range(5):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
            print("Operation completed successfully")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")
    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
