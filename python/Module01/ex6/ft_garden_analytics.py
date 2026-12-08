import typing


class Plants:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.set_plant("", 0, 0)
        if height >= 0 and age >= 0:
            self.set_plant(name, height, age)
            self.get_info()
        else:
            if height < 0:
                self.show(
                    f"{name}: Error, height can't be negative\n"
                    "Heigth create rejected"
                )
            if age < 0:
                self.show(
                    f"{name}: Error, age can't be negative\n"
                    "Age create rejected"
                )
            self.show("plant can't be created")

    def set_plant(self, name: str, height: float, age: int) -> None:
        if name == "":
            name = "Unknown plant"
        self._name: str = name
        self.__height: float = height
        self.__age: int = age
        self.count_age: int = 0
        self.count_grow: int = 0
        self.count_show: int = 0

    def set_height(self, height: float) -> None:
        if self._name == 0:
            self.show("plant no created")
            return
        if height < 0:
            self.show(
                f"{self._name}: Error, height can't be negative\n"
                "Heigth update rejected"
            )
        else:
            self.__height = height
            self.show(f"Height updated: {round(height, 2)}cm")

    def set_age(self, old: int) -> None:
        self.count_age += 1
        if self._name == 0:
            self.show("plant no created")
            return
        if old < 0:
            self.show(
                f"{self._name}: Error, age can't be negative\n"
                "Age update rejected"
            )
        else:
            self.__age = old
            self.show(f"Age updated: {old} days")

    def grow(self, number: int, growth: float) -> None:
        self.count_grow += 1
        if number == 0:
            self.__height += growth
        else:
            for _ in range(1, number + 1):
                self.__height += growth
                self.__age = self.age(self.__age)

    def age(self, age: int) -> int:
        return age + 1

    def counter_shade(self) -> None:
        pass

    def get_statistique(self) -> None:
        print(
            f"[statistics for {self._name}]\nStats: {self.count_grow} grow, "
            f"{self.count_age} age, {self.count_show} show"
        )

    def get_info(self) -> None:
        self.count_show += 1
        self.show(
            f"{self._name}: {round(self.__height, 2)}cm, "
            f"{self.__age} days old"
        )

    def get_height(self) -> float:
        return round(self.__height, 2)

    def get_age(self) -> int:
        return self.__age

    def show(self, text: str) -> None:
        return print(text)

    @staticmethod
    def check_old(number: int) -> None:
        if (number > 365):
            print(f"Is {number} days more than a year? -> True")
        else:
            print(f"Is {number} days more than a year? -> False")

    @classmethod
    def anonymous(cls) -> typing.Any:
        print("=== Anonymous")
        return cls("", 0, 0)


class Flower(Plants):
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        self.show("=== Flower")
        super().__init__(name, height, age)
        self.show(f"Color : {color}\n{name} has not bloomed yet")

    def bloom(self, color: str, number: int, growth: float) -> None:
        self.show(f"[asking the {self._name} to grow and bloom]")
        self.grow(number, growth)
        self.get_info()
        self.show(f"Color : {color}\n{self._name} is blooming beautifully!")


class Tree(Plants):
    def __init__(
        self, name: str, height: int, age: int, trunk_diameter: float
    ) -> None:
        self.show("=== Tree")
        super().__init__(name, height, age)
        self.count_shade = 0
        self.show(f"Trunk diameter: {trunk_diameter}cm")

    def counter_shade(self) -> None:
        print(f"{self.count_shade} shade")

    def produce_shade(self, trunk_diameter: float) -> None:
        self.show(f"[asking the {self._name} to produce shade]")
        self.show(
            f"Tree {self._name} now produces a shade of 200.0cm long and"
            f" {round(trunk_diameter, 2)}cm wide."
        )
        self.count_shade += 1


class Seed(Flower):
    def __init__(
        self, name: str, height: int, age: int, color: str, seed: int
    ) -> None:
        self.show("=== Seed")
        super().__init__(name, height, age, color)
        self.show(f"Color : {color}\n{name} has not bloomed yet")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Check years-old")
    Plants.check_old(30)
    Plants.check_old(400)
    print()
    rose = Flower("Rose", 15, 10, "red")
    rose.get_statistique()
    rose.bloom("red", 0, 8)
    rose.get_statistique()
    print()
    Oak = Tree("Oak", 200, 365, 5.0)
    Oak.get_statistique()
    Oak.counter_shade()
    Oak.produce_shade(5.0)
    Oak.get_statistique()
    Oak.counter_shade()
    print()
    Sunflower = Seed("sunflower", 80, 45, "yellow", 42)
    Sunflower.bloom("yellow", 30, 1.5)
    Sunflower.get_statistique()
    print()
    Shadow = Plants.anonymous()
    Shadow.get_statistique()
