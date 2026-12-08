from collections.abc import Callable


def mage_counter() -> Callable:
    compteur = 0

    def add_count():
        nonlocal compteur
        compteur += 1
        return compteur
    return add_count


def spell_accumulator(initial_power: int) -> Callable:
    power = initial_power

    def accumulate_power(adding: int):
        nonlocal power
        power += adding
        return power
    return accumulate_power


def enchantment_factory(enchantment_type: str) -> Callable:
    def add_text(item_name: str):
        return f"{enchantment_type} {item_name}"
    return add_text


def memory_vault() -> dict[str, Callable]:
    memory: dict[str, int] = {}

    def store(key: str, value: int):
        memory[key] = value

    def recall(key_found: str):
        for key in memory:
            if key == key_found:
                return memory[key_found]
        return "memory not found"
    return {"store": store, "recall": recall}


def main():
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print("counter_a call 1:", counter_a())
    print("counter_a call 2:", counter_a())
    print("counter_b call 1:", counter_b())
    print()
    print("Testing spell accumulator...")
    base = spell_accumulator(100)
    print("Base 100, add 20:", base(20))
    print("Base 100, add 30:", base(30))
    print()
    print("Testing enchantment factory...")
    text = enchantment_factory("Flaming")
    text2 = enchantment_factory("Frozen")
    print(text("Sword"))
    print(text2("Shield"))
    print()
    dict_test = memory_vault()
    dict_test['store']('secret', 42)
    dict_test['recall']('secret')
    print("Testing memory vault...")
    print("Store 'secret' = 42")
    print("Recall 'secret' =", dict_test["recall"]('secret'))
    print("Recall 'uknown' =", dict_test["recall"]('uknown'))


if __name__ == "__main__":
    main()
