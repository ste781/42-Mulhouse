from abc import ABC, abstractmethod
from ex0.pokemon_factory import Creature


class TransformCapability(ABC):
    @abstractmethod
    def transform(self):
        pass

    @abstractmethod
    def revert(self):
        pass


class Shiftling(TransformCapability, Creature):
    def __init__(self):
        super().__init__(
            "Shiftling", "Normal", "Shiftling attack normally", "Transform"
        )

    def transform(self):
        self.name_attack = f"{self.name} performs a boosted strike!"
        return f"{self.name} shifts into a sharper form!"

    def revert(self):
        self.name_attack = f"{self.name} attack normally"
        return f"{self.name} returns to normal."

    def attack(self):
        return self.name_attack


class Morhagon(TransformCapability, Creature):
    def __init__(self):
        super().__init__(
            "Morhagon", "Normal/Dragon",
            "Morhagon attack normally.", "Transform"
        )

    def transform(self):
        self.name_attack = f"{self.name} unleashes a devastating morph strike!"
        return "morphs into a dragonic battle form!"

    def revert(self):
        self.name_attack = f"{self.name} attack normally."
        return f"{self.name} stabilizes its form."

    def attack(self):
        return self.name_attack
