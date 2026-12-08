class Plants:
    def __init__(
            self, name: str, height: float, age: int, growth: float,
            number: int
            ) -> None:
        self.name: str = name
        self.height: float = height
        self.old: int = age
        self.growth: float = growth
        self.number: int = number

    def grow(self) -> None:
        for day in range(1, self.number + 1):
            self.show(day)
            self.age()
            self.height += self.growth
        print(f"Growth this week: + {round((self.growth * day), 0)}cm")
        return

    def show(self, i: int) -> None:
        print(f"=== Day {i} ===")
        print(self.get_info())

    def age(self) -> None:
        self.old += 1

    def get_info(self) -> str:
        return (
            f"{self.name.capitalize()}: {round(self.height, 1)}cm, "
            f"{self.old} days old"
        )


def main() -> None:
    print("=== Garden Plant Growth ===")
    plant = Plants("rose", 25, 30, 0.8, 7)
    Plants.grow(plant)


if __name__ == "__main__":
    main()
