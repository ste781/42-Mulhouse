from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name="", type="", attack="", base=""):
        self.name = name
        self.type = type
        self.name_attack = attack
        self.base = base

    @abstractmethod
    def attack(self):
        pass

    def describe(self) -> str:
        return f"{self.name} is a {self.type} type Creature"


class Flameling(Creature):
    def __init__(self):
        super().__init__("Flameling", "Fire", "Ember", "Flameling")

    def attack(self):
        return f"{self.name} uses {self.name_attack}!"


class Pyrodon(Creature):
    def __init__(self):
        super().__init__("Pyrodon", "Fire/Flying", "Flamethrower", "Flameling")

    def attack(self):
        return f"{self.name} uses {self.name_attack}!"


class Aquabub(Creature):
    def __init__(self):
        super().__init__("Aquabub", "Water", "Water Gun", "Aquabub")

    def attack(self):
        return f"{self.name} uses {self.name_attack}!"


class Torragon(Creature):
    def __init__(self):
        super().__init__("Torragon", "Water", "Hydro Pump", "Aquabub")

    def attack(self):
        return f"{self.name} uses {self.name_attack}!"
