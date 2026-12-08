import random


def main() -> None:
    print("=== Game Data Alchemist ===\n")
    list_player = [
        'Alice', 'bob', 'Charlie', 'dylan', 'Emma',
        'Gregory', 'john', 'kevin', 'Liam'
        ]
    print(f"Initial list of players: {list_player}")
    list_player_capital = []
    for i in list_player:
        list_player_capital.append(i.capitalize())
    print(f"New list with all names capitalized: {list_player_capital}")
    list_player_is_capital = []
    for i in list_player:
        if i.istitle():
            list_player_is_capital.append(i)
    print(f"New list of capitalized names only: {list_player_is_capital}\n")
    total_score = 0
    player = {}
    for i in list_player_capital:
        player[i] = random.randint(0, 1000)
        total_score += player[i]
    average = round((total_score / len(player)), 2)
    print(f"Score dict {player}")
    print(f"Score average is {average}")
    Best_score = {}
    for name, score in player.items():
        if score > average:
            Best_score[name] = score
    print(f"High scores: {Best_score}")


if __name__ == "__main__":
    main()
