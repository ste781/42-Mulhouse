from parser import Parser
from network import Hub
from replace import Moving
from sys import argv


def main() -> None:
    try:
        with open(argv[1], "r") as file:
            parser = Parser()
            moving = Moving()
            Hub.network(parser.parse_config(file.read()))
        moving.deplacement()
    except ValueError as e:
        print(e)
    except FileNotFoundError:
        return print("File doesn't exist")


if __name__ == "__main__":
    main()
