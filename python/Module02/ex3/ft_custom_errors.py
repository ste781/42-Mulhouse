class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class PlantNameError(GardenError):
    pass


def wilting(wilting: bool, name: str) -> bool:
    if not name:
        raise PlantNameError("Unknown plant error")
    if wilting is True:
        raise PlantError(f"Caught PlantError: The {name} plant is wilting!")
    return True


def water(tank: int) -> bool:
    if not tank > 0:
        raise WaterError("Caught WaterError: Not enough water in the tank!")
    tank = tank - 1
    return True


def garden_manager(name: str, is_wilting: bool, tank: int) -> None:
    try:
        water(tank)
        wilting(is_wilting, name)
    except GardenError as e:
        raise GardenError(e)


def main() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    error = []
    try:
        print("Testing PlantError...")
        garden_manager("tomato", True, 10)
    except GardenError as e:
        error.append(e)
        print(e)
    print()
    try:
        print("Testing WaterError...")
        garden_manager("Tomato", True, 0)
    except GardenError as e:
        error.append(e)
        print(e)
    print()
    print("Testing catching all garden errors...")
    for i in error:
        print("Caught GardenError: " + str(i).split(": ", 1)[1])
    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()
