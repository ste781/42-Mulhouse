from typing import Any, Protocol
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.list_all: list[Any] = []
        self.count = 0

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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSVplugin():
    def process_output(self, data: list[tuple[int, str]]):
        print("CSV Output:")
        show = []
        for i in data:
            value = i[1]
            if isinstance(value, dict):
                value = f"{value['log_level']}: {value['log_message']}"
                show.append(str(value))
            else:
                show.append(str(value))
        result = ",".join(show)
        print(result)


class JSONplugin():
    def process_output(self, data: list[tuple[int, str]]):
        print("JSON Output:")
        show = []
        for i in data:
            value = i[1]
            if isinstance(value, dict):
                value = f"{value['log_level']}: {value['log_message']}"
            show.append('"' + f'item_{i[0]}' + '":' + f' "{value}"')
        print("{" + ", ".join(show) + "}")


class DataStream():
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
            self.count_valid = []
            for i in self.processor:
                self.count_valid.append(i.count)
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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for i in self.processor:
            data = []
            for _ in range(nb):
                if len(i.list_all) > 0:
                    data.append(i.output())
            plugin.process_output(data)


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


def main() -> None:
    data = [
        'Hello world', [3.14, -1, 2.71],
        [
            {
                'log_level': 'WARNING',
                'log_message': 'Telnet access! Use ssh instead'
            },
            {
                'log_level': 'INFO',
                'log_message': 'User wil is connected'
            }
        ],
        42,
        ['Hi', 'five']
    ]

    data2 = [
        21, ['I love eating chocolate', 'Hi, siht si a tset', 'Stay healthy'],
        [
            {
                'log_level': 'ERROR',
                'log_message': '500 server crash'
            },
            {
                'log_level': 'NOTICE',
                'log_message': 'Certificate expires in 10 days'
            }
        ],
        [32, 42, 64, 84, 128, 168], 'World hello']

    print("=== Code Nexus - Data Pipeline ===\n")
    print("Initialize Data Stream...\n")
    stream = DataStream()
    num = NumericProcessor()
    txt = TextProcessor()
    log = LogProcessor()
    stream.print_processors_stats()
    print()
    print("Registering Processors")
    print()
    lst_proc = [num, txt, log]
    for proc in lst_proc:
        stream.register_processor(proc)
    print("Send first batch of data on stream: ", data)
    print()
    stream.process_stream(data)
    stream.print_processors_stats()
    print()
    print("Send 3 processed data from each processor to a CSV plugin:")
    # stream.output_pipeline(3, JsonExportPlugin())
    stream.output_pipeline(3, CSVplugin())
    print()
    stream.print_processors_stats()
    print()
    print("Send another batch of data: ", data2)
    print()
    stream.process_stream(data2)
    stream.print_processors_stats()
    print("\nSend 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONplugin())
    print()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
