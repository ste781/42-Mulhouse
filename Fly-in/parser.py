from typing import Any, Union

Coordinate = list[int]
SettingPair = list[str]
ZoneRecord = list[Union[str, Coordinate, list[SettingPair]]]
ConnectionCapacity = list[Union[str, int]]
ConnectionEntry = list[Union[str, ConnectionCapacity]]


class Parser():
    def valid_zone(
        self, zone: list[str], list_zone: list[ZoneRecord]
    ) -> ZoneRecord:
        if zone[0].find("-") == -1:
            try:
                name_zone: str = str(zone.pop(0))
                try:
                    coordinate_zone: Coordinate = [
                        int(zone.pop(0)),
                        int(zone.pop(0))
                    ]
                except ValueError:
                    raise ValueError("coordinate zone is not valid")
                setting: list[SettingPair] = []
                for coordinate in list_zone:
                    if coordinate[0] == name_zone:
                        raise ValueError(
                            f"This hub are the same name, {name_zone}"
                        )
                    if coordinate[1] == coordinate_zone:
                        raise ValueError(
                            f"this coordinate are same {name_zone}"
                            f" and {coordinate[0]}, {coordinate_zone}"
                        )
            except ValueError as e:
                raise ValueError(e)
            for set in zone:
                test: list[str] = set.split("=")
                if test[0] == "max_drones":
                    if test[1].isdigit():
                        test[1] = test[1]
                    else:
                        raise ValueError("Max drone is only number positive")
                if test[0] == "zone":
                    if (
                        test[1] == "normal"
                        or test[1] == "blocked"
                        or test[1] == "restricted"
                        or test[1] == "priority"
                    ):
                        pass
                    else:
                        raise ValueError(f"{test[1]} is not valid")
                setting.append(test)
            return [name_zone, coordinate_zone, setting]
        else:
            raise ValueError(f"{zone[0]} contain a dash '-' character")

    def validate_bracket(
        self, text_verify: str
    ) -> str:
        if text_verify.find('[') > -1 or text_verify.find(']') > -1:
            open_bracket = sum(
                m.count('[') for m in text_verify if m is not None
            )
            close_bracket = sum(
                m.count('[') for m in text_verify if m is not None
            )
            if (
                open_bracket != 1 or close_bracket != 1
            ) or (
                text_verify.find(']') < text_verify.find('[')
            ):
                raise ValueError('Expected format : "[XXX=... XXX=...]"')
            elif text_verify.find(']') != (len(text_verify) - 1):
                raise ValueError("Unfortanely your setting is not in []")
            return text_verify.replace("[", "").replace("]", "")
        else:
            return text_verify

    def valid_connection(
        self, connection: list[str], zone: list[ZoneRecord], start: str,
        end: str
    ) -> ConnectionEntry:
        if len(connection) < 2:
            raise ValueError(f"connection is too short {connection}")
        if connection[0] == connection[1]:
            raise ValueError("Two connection are same")
        passed: ConnectionEntry = []
        i = 0
        while connection:
            try:
                place_raw = connection.pop(0)
                place = self.validate_bracket(place_raw).split(" ")
                if place[0] == start or place[0] == end and i < 2:
                    passed.append(place.pop(0))
                    i += 1
                    if len(place) == 0:
                        continue
                for element in place:
                    for test in zone:
                        if test[0] == element and i < 2:
                            passed.append(place.pop(0))
                            i += 1
                            break
                while place:
                    if place[0].find("max_link_capacity") > -1:
                        text = place.pop(0).split("=")
                        capacity = int(text[1])
                        if capacity < 0:
                            raise ValueError(
                                "max_link_capacity can't be negative"
                            )
                        passed.append([text[0], capacity])
                    else:
                        raise ValueError(
                            f"your add a connection too much at {place}"
                        )
            except ValueError as e:
                raise ValueError(f"you're have a problem with connection: {e}")
        return passed

    def are_duplicate(self, connection: list[ConnectionEntry]) -> None:
        for k in connection:
            i = 0
            for j in connection:
                value1 = [k[0], k[1]]
                value2 = [j[0], j[1]]
                valuereverse = [k[1], k[0]]
                if value1 == value2 or valuereverse == value2:
                    i += 1
                    if i > 1:
                        raise ValueError(
                            f"value {value1} and {value2} are dupplicate"
                        )

    def validate_config(self, config_brut: dict[str, str | list[str]]) -> dict[
        str, Any
    ]:
        nb_drones_brut = config_brut.get("nb_drones")
        if (
            not nb_drones_brut
            or not isinstance(nb_drones_brut, str)
            or list(config_brut)[0] != "nb_drones"
        ):
            raise ValueError("nb_drone is not available or is invalid")
        elif int(nb_drones_brut) < 0:
            raise ValueError("nb_drone is negative")
        else:
            nb_drones = config_brut.pop("nb_drones")
        if not config_brut.get("start_hub") or not config_brut.get("end_hub"):
            raise ValueError("'start_hub' or 'end_hub' is missing")
        elif isinstance(config_brut.get("start_hub"), list) or isinstance(
            config_brut.get("end_hub"), list
        ):
            raise ValueError("Start or end are dupplicate")
        else:
            zone: list[ZoneRecord] = []
            start_hub_raw = config_brut.pop("start_hub")
            if isinstance(start_hub_raw, list):
                raise ValueError("Start or end are dupplicate")
            start_hub = self.valid_zone(
                self.validate_bracket(
                    start_hub_raw
                ).split(" "), zone
            )
            zone.append(start_hub)
            end_hub_raw = config_brut.pop("end_hub")
            if isinstance(end_hub_raw, list):
                raise ValueError("Start or end are dupplicate")
            end_hub = self.valid_zone(
                self.validate_bracket(end_hub_raw).split(" "), zone
            )
            zone.append(end_hub)
        while config_brut.get("hub"):
            hubs_list: Any = config_brut["hub"]
            hubs_list[0] = self.validate_bracket(hubs_list[0])
            zone.append(self.valid_zone(hubs_list[0].split(" "), zone))
            hubs_list.pop(0)
        connection: list[ConnectionEntry] = []
        while config_brut.get("connection"):
            connection_raw: Any = config_brut["connection"]
            start_name: Any = start_hub[0]
            end_name: Any = end_hub[0]
            connection.append(
                self.valid_connection(
                    connection_raw[0].split("-"), zone, start_name,
                    end_name
                )
            )
            connection_raw.pop(0)
        self.are_duplicate(connection)
        while config_brut:
            item = config_brut.popitem()
            if not item[1] == []:
                raise ValueError(f"You're config as this {item}")
        zone.remove(start_hub)
        zone.remove(end_hub)
        return {
            "nombre de drones": nb_drones,
            "start": start_hub,
            "end": end_hub,
            "zone": zone,
            "connection": connection
        }

    def parse_config(self, file: str) -> dict[str, Any]:
        config_lines: list[str] = file.strip().split("\n")
        config_brut: dict[str, str | list[str]] = {}
        for lines in config_lines:
            if not lines.startswith("#") and len(
                lines.strip().split(":")
            ) == 2:
                name = lines.split(":")[0].strip()
                element = lines.split(":")[1].strip()
                existing = config_brut.get(name)
                if existing:
                    if not isinstance(existing, list):
                        config_brut[name] = [existing, element]
                    else:
                        existing.append(element)
                else:
                    config_brut[name] = element
        return self.validate_config(config_brut)
