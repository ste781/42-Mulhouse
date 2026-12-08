import random
from typing import Generator


def gen_events() -> Generator[tuple[str, str], None, None]:
    name = ["Dylan", "Alice", "Bob", "Charlie"]
    action = ["run", "eat", "sleep", "grab", "release", "move"]
    while True:
        yield (random.choice(name), random.choice(action))


def consume_events(events):
    while events:
        element = random.randint(0, len(events) - 1)
        print(f"Got event from list: {events[element]}")
        events.pop(element)
        yield events


def main():
    print("=== Game Data Stream Processor ===")
    generator = gen_events()
    for _ in range(1000):
        events = next(generator)
        print(f"Event {_}: Player {events[0]} did action {events[1]}")
    events = []
    for i in range(10):
        events.append(next(generator))
    consume = consume_events(events)
    print(f"Built list of 10 events {events}")
    while len(events) > 0:
        events = next(consume)
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    main()
