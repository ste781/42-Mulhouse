from abc import ABC, abstractmethod
from ex0.pokemon_factory import Creature


class HealCapability(ABC):
    @abstractmethod
    def heal(self):
        pass


class Sproutling(HealCapability, Creature):
    def __init__(self):
        super().__init__("Sproutling", "Grass", "Vine Whip", "Heal")

    def attack(self):
        return f"{self.name} uses {self.name_attack}!"

    def heal(self) -> str:
        return f"{self.name} heals itself and other for a small amount"


class Bloomelle(HealCapability, Creature):
    def __init__(self):
        super().__init__("Bloomelle", "Grass/Fairy", "Petal Dance", "Heal")

    def attack(self):
        return f"{self.name} uses {self.name_attack}!"

    def heal(self) -> str:
        return f"{self.name} heals itself and other for a large amount"
