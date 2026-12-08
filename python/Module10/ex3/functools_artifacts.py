from collections.abc import Callable
from typing import Any
from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul


def spell_reducer(spells: list[int], operation: str) -> int:
    if operation in ["add", "multiply", "max", "min"]:
        match operation:
            case "add":
                return reduce(add, spells)
            case "multiply":
                return reduce(mul, spells)
            case "max":
                return reduce(max, spells)
            case "min":
                return reduce(min, spells)
    else:
        raise ValueError("invalide operation")
    return 0


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        'fire': partial(base_enchantment, 50, 'fire'),
        'earth': partial(base_enchantment, 50, 'earth'),
        'wind': partial(base_enchantment, 50, 'wind')
    }


def item_enchantement(power: int, enchantement: str, item: str):
    return f"{power} in your {enchantement} {item}"


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("Value is must not under 0")
    if n < 2 and n >= 0:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    ...

    @singledispatch
    def dispatch_function(spell: Any):
        return "Unknown spell type"

    @dispatch_function.register(int)
    def damage_spell(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @dispatch_function.register(str)
    def enchantement(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dispatch_function.register(list)
    def multi_cast(spell: list[Any]) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return dispatch_function


def main():
    print(
        "\nTesting spell reducer...",
        "\nSum:", spell_reducer([10, 20, 30, 40], "add"),
        "\nProduct", spell_reducer([10, 20, 3, 400], "multiply"),
        "\nMax:", spell_reducer([10, 20, 30, 40], "max"),
        "\nMin:", spell_reducer([1, 2, 3, 4], "min")
    )
    print()
    print(
        "Testing items enchantement...\n" +
        partial_enchanter(item_enchantement)['fire']("sword")
    )
    print()
    print(
        "Testing memoized fibonacci..."
        "\nFib(0):", memoized_fibonacci(0),
        "\nFib(1):", memoized_fibonacci(1),
        "\nFib(10):", memoized_fibonacci(10),
        "\nFib(15):", memoized_fibonacci(15)
    )
    dispatch = spell_dispatcher()
    print(
        "\nTesting spell dispatcher..."
        "\n" + dispatch(42),
        "\n" + dispatch("fireball"),
        "\n" + dispatch([1, 2, 3]),
        "\n" + dispatch(3.14)
    )


if __name__ == "__main__":
    main()
