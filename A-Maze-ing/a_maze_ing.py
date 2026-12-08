import sys
from typing import cast
from validate import parse_config, val_conf
from mazegen import maze, MazeConfig
from maze_output import write_maze_file, display_ascii


def show_config(file: MazeConfig) -> None:
    """Print the validated configuration to stdout."""
    print(
        "\n=== Validation ===\n"
        f"Taille     : {file['WIDTH']} x {file['HEIGHT']}\n"
        f"Entrée     : {file['ENTRY']}\n"
        f"Sortie     : {file['EXIT']}\n"
        f"Fichier    : {file['OUTPUT_FILE']}\n"
        f"Parfait    : {file['PERFECT']}\n"
        f"seed       : {file['SEED']}\n"
        "\nconfig.txt Valide !"
    )


def main() -> int:
    """Entry point: parse config,
    generate maze, and run the interactive loop."""
    if len(sys.argv) != 2:
        print("Utilisation : python3 a_maze_ing.py config.txt")
        return 1
    try:
        config_raw = parse_config(sys.argv[1])
        required = [
            "WIDTH", "HEIGHT", "ENTRY", "EXIT",
            "OUTPUT_FILE", "PERFECT", "SEED",
        ]
        if not val_conf(config_raw, required_keys=required):
            raise ValueError("Not validate file")
        config = cast(MazeConfig, config_raw)
        show_config(config)
        create_maze = maze(config)
        write_maze_file(
            config["OUTPUT_FILE"],
            create_maze[0],
            config["ENTRY"],
            config["EXIT"],
            create_maze[1],
        )
        show_solution = False
        empty_solution = (
            [[False] * config["WIDTH"] for _ in range(config["HEIGHT"])]
        )
        count_color = 0
        display_ascii(
            (create_maze[0], empty_solution),
            config["ENTRY"],
            config["EXIT"],
            count_color,
        )
        while True:
            print("1. Re-generate a new maze")
            print("2. Show/Hide path from entry to exit")
            print("3. Rotate Maze colors")
            print("4. Quit")
            sys.stdout.write("Choice? (1 - 4): ")
            sys.stdout.flush()
            number = sys.stdin.readline().strip()
            if count_color > 2:
                count_color = 0
            if number == "1":
                config["SEED"] += 1
                show_solution = False
                create_maze = maze(config)
                write_maze_file(
                    config["OUTPUT_FILE"],
                    create_maze[0],
                    config["ENTRY"],
                    config["EXIT"],
                    create_maze[1],
                )
                empty_solution = (
                    [[False] * config["WIDTH"]
                     for _ in range(config["HEIGHT"])]
                )
                display_ascii(
                    (create_maze[0], empty_solution),
                    config["ENTRY"],
                    config["EXIT"],
                    count_color,
                )
            elif number == "2":
                show_solution = not show_solution
                if show_solution:
                    print(">> Chemin affiché")
                    display_ascii(
                        create_maze,
                        config["ENTRY"],
                        config["EXIT"],
                        count_color,
                    )
                else:
                    print(">> Chemin masqué")
                    empty_solution = (
                        [[False] * config["WIDTH"]
                         for _ in range(config["HEIGHT"])]
                    )
                    display_ascii(
                        (create_maze[0], empty_solution),
                        config["ENTRY"],
                        config["EXIT"],
                        count_color,
                    )
            elif number == "3":
                count_color += 1
                if show_solution:
                    display_ascii(
                        create_maze,
                        config["ENTRY"],
                        config["EXIT"],
                        count_color,
                    )
                else:
                    display_ascii(
                        (create_maze[0], empty_solution),
                        config["ENTRY"],
                        config["EXIT"],
                        count_color,
                    )
            elif number == "4":
                print("Au revoir !")
                return 0
            else:
                print("Choix invalide, entrez un nombre entre 1 et 4.")
                continue
    except ValueError as e:
        print(f"Unexpected error -> Value error: {e}")
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
