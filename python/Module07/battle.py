from ex0.creature_factory import AquaFactory
from ex0.creature_factory import FlameFactory


def main():
    flame_factory = FlameFactory()
    water_factory = AquaFactory()
    flameling = flame_factory.create_base()
    pyrodon = flame_factory.create_evolved()
    aquabub = water_factory.create_base()
    torragon = water_factory.create_evolved()

    print(flameling.describe())
    print(flameling.attack())
    print(pyrodon.describe())
    print(pyrodon.attack())
    print()
    print(aquabub.describe())
    print(aquabub.attack())
    print(torragon.describe())
    print(torragon.attack())
    print()
    print("Testing battle")
    print(flameling.describe())
    print("vs")
    print(aquabub.describe())
    print("fight!")
    print(flameling.attack())
    print(aquabub.attack())


if __name__ == "__main__":
    print("Testing factory")
    main()
