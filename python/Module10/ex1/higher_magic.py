from collections.abc import Callable


def heal(target: str) -> str:
    return f"Heals {target}"


def fireball(target: str) -> str:
    return f"Fireball hits {target}"


def spell(target: str) -> bool:
    return target == "Dragon"


def do_int(power: int) -> int:
    return power


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def assembler(target: str):
        return tuple((spell1(target), spell2(target)))
    return assembler


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def operation(power: int):
        return base_spell(power) * multiplier
    return operation


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def spell_call(target: str):
        if condition(target):
            return spell(target)
        else:
            return "Spell fizzled"
    return spell_call


def spell_sequence(spells: list[Callable]) -> Callable:
    def list_spell(target: str):
        return list(spell(target) for spell in spells)
    return list_spell


def main() -> None:
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)("Dragon")
    print("Combined spell result:", combined[0] + ", " + combined[1])
    print("\nTesting power amplifier...")
    print(
        f"Original: {do_int(10)}, "
        f"Amplified: {power_amplifier(do_int, 3)(10)}"
    )
    print("\nTesting conditional caster...")
    for element in ["Dragon", "Reptile"]:
        print(conditional_caster(spell, fireball)(element))
    print("\nTesting spell sequence...")
    for element in spell_sequence([heal, fireball, heal])("Marc"):
        print(element)


if __name__ == "__main__":
    main()
