class Plants:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.set_plant("", 0, 0)
        if height >= 0 and age >= 0:
            self.set_plant(name, height, age)
            self.get_info()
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
            return self.show("plant no created")
        if height < 0:
            self.show(
                f"{self.__name}: Error, height can't be negative\n"
                "Heigth update rejected"
            )
        else:
            self.__height = height
            self.show(f"Height updated: {round(height, 2)}cm")

    def set_age(self, old: int) -> None:
        if self.__name == 0:
            return self.show("plant no created")
        if old < 0:
            self.show(
                f"{self.__name}: Error, age can't be negative\n"
                "Age update rejected"
            )
        else:
            self.__age = old
            self.show(f"Age updated: {old} days")

    def grow(
            self, number: int, growth: float,
            nutritional: int, harvest_season: str
    ) -> None:
        self.show(f"[make tomato grow and age for {number} days]")
        for _ in range(1, number + 1):
            self.__height += growth
            nutritional += 1
            self.__age = self.age(self.__age)
        self.show(
            f"Harvest season: {harvest_season}\nNutritional value = "
            f"{nutritional}"
        )

    def age(self, age: int) -> int:
        return age + 1

    def get_info(self) -> None:
        self.show(
            f"{self.__name}: {round(self.__height, 2)}cm,"
            f" {self.__age} days old"
        )

    def get_height(self) -> float:
        return round(self.__height, 2)

    def get_age(self) -> int:
        return self.__age

    def show(self, text: str) -> None:
        print(text)


class Flower(Plants):
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        self.show("=== Flower")
        super().__init__(name, height, age)
        self.show(f"Color : {color}\nRose has not bloomed yet")
        self.bloom(color)
        print()

    def bloom(self, color: str) -> None:
        self.show("[asking the rose to bloom]")
        self.get_info()
        self.show(f"Color : {color}\nRose is blooming beautifully!")


class Tree(Plants):
    def __init__(
        self, name: str, height: int, age: int, trunk_diameter: float
    ) -> None:
        self.show("=== Tree")
        super().__init__(name, height, age)
        self.show(f"Trunk diameter: {trunk_diameter}cm")
        self.produce_shade(trunk_diameter)
        print()

    def produce_shade(self, trunk_diameter: float) -> None:
        self.show("[asking the oak to produce shade]")
        self.show(
            f"Tree Oak now produces a shade of 200.0cm long and "
            f"{round(trunk_diameter, 2)}cm wide."
        )


class Vegetable(Plants):
    def __init__(
        self, name: str, height: int, age: int,
        harvest_season: str, nutritional_value: int
    ) -> None:
        self.show("=== Vegetable")
        super().__init__(name, height, age)
        self.show(
            f"Harvest season: {harvest_season}\n"
            f"Nutritional value = {nutritional_value}"
        )
        self.grow(20, 2.1, nutritional_value, harvest_season)


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    rose = Flower("Rose", 15, 10, "red")
    oak = Tree("Oak", 200, 365, 5.0)
    tomato = Vegetable("Tomato", 5, 10, "April", 0)
