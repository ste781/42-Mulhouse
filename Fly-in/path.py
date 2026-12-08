from network import Hub
from typing import Any


class Path():
    @staticmethod
    def find_path(
        final_path: list[Hub],
        pos: Hub,
        path: list[Hub],
        start: Hub,
        visited: list[Hub]
    ) -> list[Hub] | None:
        possibilty = []
        for i in path:
            for j in i.link_to:
                if j == pos.name and i not in visited:
                    possibilty.append(i)
        for current_way in possibilty:
            if current_way not in visited:
                visited.append(current_way)
                if current_way == start:
                    final_path.append(start)
                    return final_path
                else:
                    Path.find_path(
                        final_path, current_way, path, start, visited
                    )
                    if start in final_path:
                        final_path.append(current_way)
                        return final_path
        return None

    @staticmethod
    def path_to_end(
        hub_list: list[Hub], max_link_capacity: list[list[Any]], start: Hub
    ) -> list[Hub] | None:
        end = hub_list[1]
        accurate_round = [start]
        path = {start: None}
        while end not in accurate_round:
            next_round = []
            for current_area in accurate_round:
                for neighbor in current_area.link_to.values():
                    if current_area == start and neighbor[0] not in path and (
                        neighbor[0].setting.get("zone") != "blocked"
                    ) and len(
                        neighbor[0].all_drones
                    ) < int(neighbor[0].setting["max_drones"]):
                        for link in max_link_capacity:
                            if link[0] == start.name and (
                                link[1] == neighbor[0].name
                            ) and link[2] > 0:
                                area_start: Any = current_area
                                path[neighbor[0]] = area_start
                    elif current_area != start and (
                        neighbor[0] not in path
                        ) and (
                        neighbor[0].setting.get("zone") != "blocked"
                    ):
                        area: Any = current_area
                        path[neighbor[0]] = area
                    next_round.append(neighbor[0])
            accurate_round = next_round
            next_round = []
        list_final_path: list[list[Hub]] = []
        while True:
            if Path.find_path([], end, list(path), start, []) is None:
                break
            current_path: Any = Path.find_path(
                [], end, list(path), start, []
            )
            current_path.append(end)
            if current_path[1].setting.get("zone") == "priority":
                list_final_path.insert(0, current_path)
            else:
                list_final_path.append(current_path)
            if len(current_path) <= 2:
                break
            del path[current_path[1]]
        if list_final_path == []:
            return None
        return list_final_path[0]
