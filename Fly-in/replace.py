from typing import Any

from path import Path
from network import Hub


class Moving():
    def print_hub(self, drones_positions: dict[str, Hub]) -> None:
        for zone in Hub.hub:
            print(zone.name, ":", " ".join(i for i in zone.all_drones))
        print("_" * 80, "\n")

    def text_rgb(self, color: tuple[int, int, int], text: str) -> str:
        return f"\033[38;2;{color[0]};{color[1]};{color[2]}m{text}\033[0m"

    def find_drones_link(self) -> tuple[dict[str, Hub], list[list[Any]]]:
        each_drones = {}
        max_drones = {}
        link = []
        for zone in Hub.hub:
            for drone in zone.all_drones:
                if zone.position != "end":
                    each_drones[drone] = zone
            for liaison in zone.link_to:
                link.append(
                    [
                        zone.name,
                        zone.link_to[liaison][0].name,
                        zone.link_to[liaison][1]
                    ]
                )
            max_drones[zone] = zone.setting["max_drones"]
        return each_drones, link

    def move_drones(self, next_position: Hub, drone: str) -> None:
        for zone in Hub.hub:
            if zone == next_position and drone not in zone.all_drones:
                zone.all_drones.append(drone)
            elif zone != next_position and drone in zone.all_drones:
                zone.all_drones.remove(drone)

    def lap(self, stay_drones: list[str]) -> dict[str, Hub]:
        drones_positions, link = self.find_drones_link()
        drone_move = {}
        trigger = 0
        while trigger == 0:
            remove_drone = []
            for drone in list(drones_positions):
                path: list[Hub] | None = Path.path_to_end(
                    Hub.hub, link, drones_positions[drone]
                )
                if path is not None:
                    if (
                        drones_positions[drone].setting.get(
                            "zone"
                        ) == "restricted"
                    ) and drone not in stay_drones:
                        stay_drones.append(drone)
                        remove_drone.append(drone)
                        continue
                    elif drone in stay_drones:
                        stay_drones.remove(drone)
                    for i in link:
                        if (
                            i[0] == path[0].name
                        ) and i[1] == path[1].name and i[2] > 0:
                            i[2] -= 1
                            drone_move[drone] = path[1]
                            self.move_drones(
                                path[1],
                                drone
                            )
                            remove_drone.append(drone)
            if remove_drone == []:
                trigger = 1
            else:
                for remove in remove_drone:
                    del drones_positions[remove]
        return drone_move

    def deplacement(self) -> None:
        count: int = 0
        link: list[list[Any]] = []
        stay_drones: list[str] = []
        count_movement: list[dict[str, Hub]] = []
        end_zone = Hub.hub[1]
        drones_positions, link = self.find_drones_link()
        path: list[Hub] | None = Path.path_to_end(
            Hub.hub, link, Hub.hub[0]
        )
        if path is None:
            raise ValueError(
                f"It's impossible to find a way between {
                    Hub.hub[0].name
                } and {Hub.hub[1].name}"
            )
        print("_" * 80, "\n")
        while any(drones_positions[i] != end_zone for i in list(
            drones_positions
        )):
            count += 1
            count_movement.append(self.lap(stay_drones))
            print(
                " ".join(
                    f"D{drone}-<{self.text_rgb(
                        drones_positions[drone].color,
                        drones_positions[drone].name
                    )}>" for drone in list(
                        drones_positions
                    )
                ),
                "\ndrone movement =", " ".join(
                    "D" + i + "-" + count_movement[-1][i].name for i in list(
                        count_movement[-1]
                    )
                ),
                "\n"
            )
            drones_positions, link = self.find_drones_link()
        print("_" * 80, "\n")
        print(str(count), "tour(s)")
