from abc import ABC, abstractmethod


class BattleStrategy(ABC):
    @abstractmethod
    def act(self):
        pass

    @abstractmethod
    def is_valid(self, Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def act(self, Creature):
        if self.is_valid(Creature):
            print(self.attack(Creature))
            return
        raise ValueError(
            f"Invalide Creature '{Creature.name}' for this Normal strategy"
        )

    def attack(self, Creature):
        return Creature.attack()

    def is_valid(self, Creature) -> bool:
        return Creature.type


class AgressiveStrategy(BattleStrategy):
    def act(self, Creature):
        if self.is_valid(Creature):
            print(self.transform(Creature))
            print(self.attack(Creature))
            print(self.revert(Creature))
            return
        raise ValueError(
            f"Invalide Creature '{Creature.name}' for this Aggressive strategy"
        )

    def is_valid(self, Creature) -> bool:
        return Creature.base == "Transform"

    def transform(self, Creature):
        return Creature.transform()

    def attack(self, Creature):
        return Creature.attack()

    def revert(self, Creature):
        return Creature.revert()


class DefensiveStrategy(BattleStrategy):
    def act(self, Creature):
        if self.is_valid(Creature):
            print(self.attack(Creature))
            print(self.heal(Creature))
            return
        raise ValueError(
            f"Invalide Creature '{Creature.name}' for this Defensive strategy"
        )

    def is_valid(self, Creature) -> bool:
        return Creature.base == "Heal"

    def attack(self, Creature):
        return Creature.attack()

    def heal(self, Creature):
        return Creature.heal()
