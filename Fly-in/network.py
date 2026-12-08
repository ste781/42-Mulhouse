from typing import Any


class Hub():
    hub: list["Hub"] = []

    def __init__(
        self, hub_list: list[str],
        position: str = "middle"
    ) -> None:
        self.all_drones: list[str] = []
        self.name: str = hub_list[0]
        self.position: str = position
        self.coord_x: str | int = hub_list[1][0]
        self.coord_y: str | int = hub_list[1][1]
        self.setting: dict[str, int | str] = {}
        self.link_to: dict[str, tuple["Hub", int]] = {}
        color: dict[str, tuple[int, int, int]] = {
            "green": (0, 128, 0),
            "red": (255, 0, 0),
            "purple": (128, 0, 128),
            "black": (0, 0, 0),
            "brown": (165, 42, 42),
            "orange": (255, 165, 0),
            "maroon": (101, 67, 33),
            "blue": (0, 0, 255),
            "gold": (255, 215, 0),
            "darkred": (139, 0, 0),
            "crimson": (220, 20, 60),
            "violet": (238, 130, 238),
            "rainbow": (255, 255, 255),
            "cyan": (0, 255, 255),
            "white": (255, 255, 255),
            "gray": (128, 128, 128),
            "yellow": (255, 255, 0),
            "lime": (0, 255, 0),
            "magenta": (255, 0, 255)
        }
        list_color: list[str] = [
            "green", "red", "purple", "black", "brown", "orange", "maroon",
            "white", "blue", "gold", "darkred", "crimson", "violet", "rainbow",
            "cyan", "gray", "yellow", "lime", "magenta"
        ]
        valid: list[str] = ["color", "zone", "max_drones"]
        for parameters in hub_list[2]:
            if parameters[0] in valid:
                if parameters[0] == "color":
                    valid.remove(parameters[0])
                    if parameters[1] in list_color:
                        self.color: tuple[int, int, int] = color[parameters[1]]
                    else:
                        raise ValueError(f"color '{parameters[1]}' is invalid")
                else:
                    valid.remove(parameters[0])
                    self.setting[parameters[0]] = parameters[1]
            else:
                raise ValueError(
                    f"{parameters[0]} is not valid setting or it's duplicate"
                )
        if "color" in valid:
            self.color = color["gray"]
        if not self.setting.get("max_drones"):
            self.setting["max_drones"] = 1
        self.hub.append(self)

    def add_connexion(self, zone: "Hub", max_capacity: int) -> None:
        self.link_to[zone.name] = (zone, max_capacity)

    def set_drones(self, number_of_drones: int) -> None:
        self.number_of_drones = number_of_drones
        for drone in range(number_of_drones):
            self.all_drones.append(str(drone))

    @staticmethod
    def network(zone_dict: dict[str, Any]) -> list["Hub"]:
        try:
            list_zone: dict[str, "Hub"] = {
                zone_dict["start"][0]: Hub(
                    zone_dict["start"], "start"
                ),
                zone_dict["end"][0]: Hub(
                    zone_dict["end"], "end"
                )
            }
        except ValueError as e:
            raise ValueError(e)
        list_zone[zone_dict["start"][0]].set_drones(
            int(zone_dict["nombre de drones"])
        )
        for zone in zone_dict["zone"]:
            try:
                list_zone[zone[0]] = Hub(zone)
            except ValueError as e:
                raise ValueError(e)
        for link in zone_dict["connection"]:
            if list_zone[link[0]] and len(link) == 3:
                list_zone[link[0]].add_connexion(
                    list_zone[link[1]], link[2][1]
                )
            elif list_zone[link[0]]:
                list_zone[link[0]].add_connexion(
                    list_zone[link[1]], 1
                )
        return Hub.hub
