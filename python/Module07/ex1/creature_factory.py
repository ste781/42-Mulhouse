from ex0 import creature_factory
from . import pokemon_heal
from . import pokemon_transform


class HealingCreatureFactory(creature_factory.CreatureFactory):
    def create_base(self):
        return pokemon_heal.Sproutling()

    def create_evolved(self):
        return pokemon_heal.Bloomelle()


class TransformCreatureFactory(creature_factory.CreatureFactory):
    def create_base(self):
        return pokemon_transform.Shiftling()

    def create_evolved(self):
        return pokemon_transform.Morhagon()
