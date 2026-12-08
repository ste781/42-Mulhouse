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

    def output(self) -> tuple[int, str]:
        if len(self.list_all) == 0:
            raise ValueError("There is nothing to return")
        oldest: tuple[int, str] = self.list_all.pop(0)
        return (oldest)


class Datastream():
    def __init__(self):
        self.processor = []
        self.fail = []
        self.count_valid = []

    def register_processor(self, proc: DataProcessor) -> None:
        if proc:
            self.processor.append(proc)
        return

    def process_stream(self, stream: list[Any]) -> None:
        try:
            for i in stream:
                found = False
                for j in self.processor:
                    if j.validate(i) is True:
                        j.ingest(i)
                        found = True
                        break
                if found is False:
                    self.fail.append(i)
            for i in self.processor:
                self.count_valid.append(len(i.list_all))
            return
        except Exception:
            raise Exception("Erreur pas de processeur")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if self.processor:
            j = 0
            for i in self.processor:
                if i.validate(0):
                    type = "Numeric"
                elif i.validate(""):
                    type = "Text"
                elif i.validate({"": ""}):
                    type = "Log"
                else:
                    print("what are you doing men")
                print(
                    f"{type} Processor: total {self.count_valid[j]}"
                    " items processed,"
                    f" remaining {len(i.list_all)} on processor"
                )
                j += 1
        else:
            print("No processor found, no data")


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


def consume(list: DataProcessor, number: int):
    for i in range(0, number):
        list.output()


def main():
    list_element = []
    test1 = Datastream()
    test2 = Datastream()

    num = NumericProcessor()
    num2 = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    print("=== Code Nexus - Data Stream ===\n\nInitialize Data Stream...")
    test1.process_stream(list_element)
    test1.print_processors_stats()

    print("\nRegistering Numeric Processor\n")

    list_element = [
        'Hello world',
        [3.14, -1, 2.71],
        [{'log_level': 'WARNING',
            'log_message': 'Telnet access! Use ssh instead'},
         {'log_level': 'INFO', 'log_message': 'User wil is connected'}],
        42,
        ['Hi', 'five']
    ]
    test1.register_processor(num)
    print(f"Send first batch of data on stream: {list_element}")
    test1.process_stream(list_element)
    for i in test1.fail:
        print(
            f"DataStream error - Can't process element in stream: {i}"
        )
    test1.print_processors_stats()

    print()
    print("Registering other data processors\nSend the same batch again")
    list_element = [
        12,
        [14, 3, 754, 76],
        "hello tout le monde",
        "Hello everybody", "its a good test",
        [234, 34693, 2003],
        [{'Prenom': 'Jean'}, {'Prenom': 'Marc'}],
    ]
    test2.register_processor(num2)
    test2.register_processor(text)
    test2.register_processor(log)
    test2.process_stream(list_element)
    test2.print_processors_stats()
    print()
    print(
        "Consume some elements from the data processors: "
        "Numeric 3, Text 2, Log 1"
    )
    consume(test2.processor[0], 3)
    consume(test2.processor[1], 2)
    consume(test2.processor[2], 1)
    test2.print_processors_stats()


if __name__ == "__main__":
    main()
