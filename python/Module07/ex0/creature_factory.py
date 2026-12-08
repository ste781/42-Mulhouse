from abc import ABC, abstractmethod
from . import pokemon_factory


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self):
        pass

    @abstractmethod
    def create_evolved(self):
        pass


class FlameFactory(CreatureFactory):
    def create_base(self):
        return pokemon_factory.Flameling()

    def create_evolved(self):
        return pokemon_factory.Pyrodon()


class AquaFactory(CreatureFactory):
    def create_base(self):
        return pokemon_factory.Aquabub()

    def create_evolved(self):
        return pokemon_factory.Torragon()
