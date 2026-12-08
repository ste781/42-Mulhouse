class Plants:
    def __init__(self, name: str, height: int, age: int):
        self.name: str = name
        self.height: int = height
        self.age: int = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def main() -> None:
    print("=== Garden Plant Registry ===")
    plant1 = Plants("Rose", 25, 30)
    plant2 = Plants("Sunflower", 80, 45)
    plant3 = Plants("Cactus", 15, 120)
    total_plant = [plant1, plant2, plant3]
    for plant in total_plant:
        plant.show()


if __name__ == "__main__":
    main()
