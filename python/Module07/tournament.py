from ex2.battle_strategy import (
    NormalStrategy, AgressiveStrategy, DefensiveStrategy
)
from ex0 import AquaFactory, FlameFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory


def battle(opponant: list[tuple]):
    for i in range(len(opponant)):
        for j in range(i + 1, len(opponant)):
            print("\n* Battle *")
            creature1 = opponant[i][0].create_base()
            creature2 = opponant[j][0].create_base()
            print(creature1.describe())
            print("vs.")
            print(creature2.describe())
            print(" now fight!")
            opponant[i][1].act(creature1)
            opponant[j][1].act(creature2)


def main():
    list_opponant = [
        (FlameFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ]
    print(
        "Tournament 0 (basic)\n"
        " [ (Flameling+Normal), (Healing+Defensive) ]\n"
        "*** Tournament ***"
        )
    print(len(list_opponant), "opponents involved")
    try:
        battle(list_opponant)
    except Exception as e:
        print("Battle error, aborting tournament:", e)
    print()
    list_opponant = [
        (FlameFactory(), AgressiveStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ]
    print(
        "Tournament 1 (error)\n"
        " [ (Flameling+Aggressive), (Healing+Defensive) ]\n"
        "*** Tournament ***"
        )
    print(len(list_opponant), "opponents involved")
    try:
        battle(list_opponant)
    except Exception as e:
        print("Battle error, aborting tournament:", e)
    print()
    list_opponant = [
        (AquaFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
        (TransformCreatureFactory(), AgressiveStrategy())
    ]
    print(
        "Tournament 2 (multiple)\n"
        "  (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]\n"
        "*** Tournament ***"
        )
    print(len(list_opponant), "opponents involved")
    try:
        battle(list_opponant)
    except Exception as e:
        print("Battle error, aborting tournament:", e)


if __name__ == "__main__":
    main()
