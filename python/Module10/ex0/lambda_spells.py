def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return list(sorted(artifacts, key=lambda m: m['power'], reverse=True))


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: "* " + s + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {
        'max_power': max(mages, key=lambda m: m['power'])['power'],
        'min_power': min(mages, key=lambda m: m['power'])['power'],
        'avg_power': round((sum(m['power'] for m in mages) / len(mages)), 2)
    }


def main():
    print(
        "Testing Artifact Sorter\n",
        artifact_sorter(
            [{'name': 'Jean', 'power': 100}, {'name': 'Marc', 'power': 120}]
        )
    )
    print(
        "Testing Power Filter\n",
        power_filter(
            [{'name': 'Jean', 'power': 100}, {'name': 'Marc', 'power': 120}],
            120
        )
    )
    print(
        "Testing Spell Transformer\n",
        spell_transformer(
            ["Jean", "Marc"]
        )
    )
    print(
        "Testing Mage Stats\n",
        mage_stats(
            [{'name': 'Jean', 'power': 100}, {'name': 'Marc', 'power': 120}]
        )
    )
    print()
    print("Testing artifact sorter...")
    test = artifact_sorter(
        [
            {'name': 'Fire Staff', 'power': 92},
            {'name': 'Crystal Orb ', 'power': 85}
        ]
    )
    print(
        f"{test[0]['name']} ({test[0]['power']} power)"
        f" comes before {test[1]['name']} ({test[1]['power']} power)\n"
    )
    print("Testing spell transformer...")
    test = spell_transformer(["fireball", "heal", "shield"])
    for word in test:
        print(word, end=" ")
    print()


if __name__ == "__main__":
    main()
