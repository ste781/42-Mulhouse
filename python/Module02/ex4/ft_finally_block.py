class PlantError(Exception):
    pass


def water_plant(plant_name: str) -> None:
    if not (plant_name[0] >= 'A' and plant_name[0] <= 'Z'):
        raise PlantError(
            "Caught PlantError: Invalid plant name to water: "
            f"'{plant_name}'\n.. ending tests and returning to main"
        )
    else:
        print(f"Watering {plant_name}: [OK]")


def water(list_plant: list[str]) -> None:
    try:
        i = 0
        while i < 3:
            water_plant(list_plant[i])
            i += 1
    except PlantError as e:
        print(e)
        raise
    finally:
        print("Closing watering system\n")


def test_watering_system() -> None:
    print("=== Garden Watering System ===")
    print()
    list_plant = ["Tomato", "Lettuce", "Carrots"]
    list_plant2 = ["Tomato", "lettuce", "Carrots"]
    try:
        print("Testing valid plants...")
        print("Opening watering system")
        water(list_plant)
    except Exception:
        print("Cleanup always happens, even with errors!")
    try:
        print("Testing invalid plants...")
        print("Opening watering system")
        water(list_plant2)
        print("Everything is fine :)")
    except Exception:
        print("Cleanup always happens, even with errors!")
    return


if __name__ == "__main__":
    test_watering_system()
