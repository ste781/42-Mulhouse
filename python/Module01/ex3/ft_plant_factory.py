class Plants:
    def __init__(
        self, name: str, starting_height: float, starting_age: int
    ) -> None:
        self.name: str = name.capitalize()
        self.age: int = starting_age
        self.height: float = starting_height

    def show(self) -> str:
        return (
            f"Created: {self.name} {round(self.height, 2)}cm, "
            f"{self.age} days old"
        )


def main() -> None:
    print("=== Plant Factory Output ===")
    print(Plants.show(Plants("rose", 25.0, 30)))
    print(Plants.show(Plants("oak", 200.0, 365)))
    print(Plants.show(Plants("cactus", 5.0, 90)))
    print(Plants.show(Plants("sunflower", 80.0, 45)))
    print(Plants.show(Plants("fern", 15.0, 120)))


if __name__ == "__main__":
    main()
