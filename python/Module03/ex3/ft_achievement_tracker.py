import random


def gen_player_achievements(achievement):
    maxi = random.randint(1, len(achievement))
    listplayer = [""] * maxi
    j = 0
    result = []
    while j < maxi:
        listplayer[j] = random.choice(achievement)
        j += 1
    result = set(listplayer)
    return result


def main():
    list_achievement = ['Crafting Genius', 'Strategist', 'World Savior',
                        'Speed Runner', 'Survivor', 'Master Explorer',
                        'Treasure Hunter', 'Unstoppable', 'First Steps',
                        'Collector Supreme', 'Untouchable', 'Sharp Mind',
                        'Boss Slayer']
    listname = ["Alice", "Bob", "Charlie", "Dylan"]
    list_dico = []
    for i in listname:
        dico = {
            "nom": i,
            "achievements": gen_player_achievements(list_achievement)
        }
        list_dico.append(dico)
        print(f'Player {dico["nom"]}: {dico["achievements"]}')
    print()
    print(f"All distinct achievements: {list_achievement}")
    common = list_dico[0]["achievements"]
    for a in list_dico:
        common = common.intersection(a["achievements"])
    print()
    print(f"Common achievements: {common}")
    for a in list_dico:
        share = set()
        for b in list_dico:
            if a != b:
                share = share.union(b["achievements"])
        print(f'Only {a["nom"]} has: {a["achievements"].difference(share)}')
    print()
    for a in list_dico:
        print(f'{a["nom"]} is missing:'
              f' {set(list_achievement).difference(a["achievements"])}')


if __name__ == "__main__":
    main()
