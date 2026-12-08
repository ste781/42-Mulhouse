from ex1.creature_factory import HealingCreatureFactory
from ex1.creature_factory import TransformCreatureFactory


def main():
    healingFactory = HealingCreatureFactory()
    transformFactory = TransformCreatureFactory()
    sproutling = healingFactory.create_base()
    bloomelle = healingFactory.create_evolved()
    shiftling = transformFactory.create_base()
    morhagon = transformFactory.create_evolved()

    print("Testing factory with healing capability")
    print("  base:")
    print(sproutling.describe())
    print(sproutling.attack())
    print(sproutling.heal())
    print("evolued:")
    print(bloomelle.describe())
    print(bloomelle.attack())
    print(bloomelle.heal())
    print()
    print("Testing factory with transform capability")
    print("  base:")
    print(shiftling.describe())
    print(shiftling.attack())
    print(shiftling.transform())
    print(shiftling.attack())
    print(shiftling.revert())
    print("evolued:")
    print(morhagon.describe())
    print(morhagon.attack())
    print(morhagon.transform())
    print(morhagon.attack())
    print(morhagon.revert())


if __name__ == "__main__":
    main()
