from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.list_all: list[Any] = []
        self.count: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, Any]:
        if len(self.list_all) == 0:
            raise ValueError("There is nothing to return")
        oldest: tuple[int, str] = self.list_all.pop(0)
        return (oldest)


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        elif isinstance(data, list):
            for i in data:
                if not isinstance(i, (int, float)):
                    return False
            return True
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        try:
            if self.validate(data):
                print(f"Processing data: {data}")
                if isinstance(data, list):
                    for i in data:
                        self.list_all.append((self.count, i))
                        self.count += 1
                elif isinstance(data, int | float):
                    self.list_all.append((self.count, data))
                    self.count += 1
            else:
                raise ValueError()
        except Exception:
            raise Exception(
                    f"Test invalid ingestion of string '{data}' "
                    "without prior validation:\n"
                    "Got exception: Improper numeric data"
                )


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: str | list[str]) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            for i in data:
                if not isinstance(i, str):
                    return False
            return True
        else:
            return False

    def ingest(self, data: Any) -> None:
        try:
            if self.validate(data):
                print(f"Processing data: {data}")
                if isinstance(data, list):
                    for i in data:
                        self.list_all.append((self.count, i))
                        self.count += 1
                elif isinstance(data, str):
                    self.list_all.append((self.count, data))
                    self.count += 1
            else:
                raise ValueError()
        except Exception:
            raise Exception(
                f"Test invalid ingestion of string '{data}' "
                "without prior validation:\n"
                "Got exception: Improper text data"
            )


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: dict[str, str] | list[dict[str, str]]) -> bool:
        if isinstance(data, dict):
            for key, value in data.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    return False
            return True
        elif isinstance(data, list):
            for i in data:
                if not isinstance(i, dict):
                    return False
                for j in i:
                    if not isinstance(j, str):
                        return False
            return True
        else:
            return False

    def ingest(self, data: Any) -> None:
        try:
            if self.validate(data):
                print(f"Processing data: {data}")
                if isinstance(data, list):
                    for i in data:
                        self.list_all.append((self.count, i))
                        self.count += 1
                elif isinstance(data, dict):
                    self.list_all.append((self.count, data))
                    self.count += 1
            else:
                raise ValueError()
        except Exception:
            raise Exception(
                f"Test invalid ingestion of string '{data}' "
                "without prior validation:\n"
                "Got exception: Improper log data"
            )


def main() -> None:
    test: DataProcessor = NumericProcessor()
    print("Testing Numeric Processor...")
    print(f"Trying to validate input '42': {test.validate(42)}")
    print(f"Trying to validate input 'Hello': {test.validate('Hello')}")
    try:
        test.ingest("foo")
    except Exception as e:
        print(e)
    try:
        test.ingest([1, 2, 3, 4, 5])
    except Exception as e:
        print(e)
    print("Extrating 3 values...")
    i = 0
    while i < 3:
        result = test.output()
        print(f"Numeric value {result[0]}: {result[1]}")
        i += 1
    test1: DataProcessor = TextProcessor()
    print("\nTesting Text Processor...")
    print(f"Trying to validate input '42': {test1.validate(42)}")
    try:
        test1.ingest(['Hello', 'Nexus', 'World'])
    except Exception as e:
        print(e)
    print("Extrating 1 values...")
    result = test1.output()
    print(f"Numeric value {result[0]}: {result[1]}")

    test2: DataProcessor = LogProcessor()
    print("\nTesting Log Processor...")
    print(f"Trying to validate input 'Hello': {test2.validate('Hello')}")
    try:
        test2.ingest(
            [{'log_level': 'NOTICE', 'log_message': 'Connection to server'},
             {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
        )
    except Exception as e:
        print(e)
    print("Extrating 2 values...")
    i = 0
    while i < 2:
        result = test2.output()
        value = ": ".join(result[1].values())
        print(f"log entry {result[0]}: {value}")
        i += 1


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")
    main()
