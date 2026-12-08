import math


def get_player_pos() -> tuple[float | int, float | int, float | int]:
    while True:
        pos = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            result = pos.split(',', 3)
            if not len(result) == 3:
                print("Invalid syntax")
                raise ValueError
            coords = []
            for i in result:
                try:
                    coords.append(round(float(i), 1))
                except ValueError:
                    print(
                        f"Error on parameter '{i}': "
                        f"could not convert string to float: '{i}'"
                    )
                    raise ValueError
        except ValueError:
            continue
        print(f"Got a first tuple: ({coords[0]}, {coords[1]}, {coords[2]})")
        return (coords[0], coords[1], coords[2])


def main() -> None:
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    p1 = get_player_pos()
    print(f"It includes: X={p1[0]}, Y={p1[1]}, Z={p1[2]})")
    print(
        "Distance to center: "
        f"{round(math.sqrt((0-p1[0])**2 + (0-p1[1])**2 + (0-p1[2])**2), 4)}"
    )
    print()
    print("Get a second set of coordinates")
    p2 = get_player_pos()
    distance = round(
        math.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2 + (p2[2]-p1[2])**2), 4
    )
    print(f"Distance between the 2 sets of coordinates: {distance}")
    return


if __name__ == "__main__":
    main()
