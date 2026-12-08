class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.set_plant("", 0, 0)
        if height >= 0 and age >= 0:
            self.set_plant(name, height, age)
            print(
                f"Plant created: {self.__name}: {round(self.__height, 2)}cm, "
                f"{self.__age} days old"
            )
        else:
            if height < 0:
                print(
                    f"{name}: Error, height can't be negative\n"
                    "Heigth create rejected"
                )
            if age < 0:
                print(
                    f"{name}: Error, age can't be negative\n"
                    "Age create rejected"
                )
            print("plant can't be created")

    def set_plant(self, name: str, height: float, age: int) -> None:
        self.__name: str = name
        self.__height: float = height
        self.__age: int = age

    def set_height(self, height: float) -> None:
        if self.__name == 0:
            return print("plant no created")
        if height < 0:
            print(
                f"{self.__name}: Error, height can't be negative\n"
                "Heigth update rejected"
            )
        else:
            self.__height = height
            print(f"Height updated: {round(height, 2)}cm")

    def set_age(self, age: int) -> None:
        if self.__name == 0:
            return print("plant no created")
        if age < 0:
            print(
                f"{self.__name}: Error, age can't be negative\n"
                "Age update rejected"
            )
        else:
            self.__age = age
            print(f"Age updated: {age} days")

    def get_height(self) -> float:
        return round(self.__height, 2)

    def get_age(self) -> int:
        return self.__age

    def show(self) -> None:
        print(
            f"Current state: {self.__name}: {round(self.get_height(), 2)}cm,"
            f" {self.get_age()} days old"
        )


def main() -> None:
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15.0, 10)
    print()
    plant.set_height(25)
    plant.set_age(30)
    print()
    plant.set_age(-30)
    plant.set_height(-5)
    print()
    plant.show()


if __name__ == "__main__":
    main()
