import sys
from typing import TypedDict

Items = TypedDict('Items', {'name': str, 'number': int})


class RedundantError(Exception):
    pass


def main() -> None:
    print("=== Inventory System Analysis ===")
    list_parameters = sys.argv[1:]
    list_error = []
    for i in list_parameters:
        trigger = 0
        for j in i:
            if j == ':':
                trigger = 1
        if trigger == 0:
            list_error.append(f"Error - invalid parameter '{i}'")
            list_parameters.remove(i)
    list_items: list[Items] = []
    name_list = []
    inventory: dict[str, int] = {}
    total_items = 0
    for i in list_parameters:
        separate_items = i.split(':', 1)
        try:
            for j in inventory:
                if separate_items[0] == j:
                    error = (
                        f"Redundant item '{separate_items[0]}' - discarding"
                    )
                    raise RedundantError(error)
            items: Items = {
                "name": str(separate_items[0]),
                "number": int(separate_items[1])
            }
            list_items.append(items)
            name_list.append(separate_items[0])
            inventory[separate_items[0]] = int(separate_items[1])
            total_items += int(separate_items[1])
        except RedundantError as e:
            print(e)
        except ValueError:
            for k in list_error:
                print(k)
                list_error.remove(k)
            try:
                print(
                    f"Quantity error for '{separate_items[0]}': invalid "
                    f"literal for int() with base 10: '{separate_items[1]}'"
                )
            except ValueError:
                continue
    for k in list_error:
        print(k)
        list_error.remove(k)
    if not list_items:
        print("nothing has been send")
        return
    print(f"Got inventory: {inventory}")
    print(f"Item list: {name_list}")
    print(f"Total quantity of the {len(list_items)} items: {total_items}")
    most_abundant = list_items[0]["number"]
    least_abundant = list_items[0]["number"]
    most = (
        f"Item most abundant: {list_items[0]['name']} "
        f"with quantity {list_items[0]['number']}"
    )
    least = (
        f"Item least abundant: {list_items[0]['name']} "
        f"with quantity {list_items[0]['number']}"
    )
    for item in list_items:
        print(
            f"Item {item['name']} "
            f"represents {round((100 * item['number']) / total_items, 1)}%"
        )
        if item["number"] > most_abundant:
            most_abundant = item["number"]
            most = (
                f"Item most abundant: {item['name']} "
                f"with quantity {item['number']}"
            )
        if item["number"] < least_abundant:
            least_abundant = item["number"]
            least = (
                f"Item least abundant: {item['name']} "
                f"with quantity {item['number']}"
            )
    print(f"{most}\n{least}")
    list_items.append({"name": "magic_item", "number": 1})
    inventory[items["name"]] = items["number"]
    print(f"Updated inventory: {inventory}")
    return


if __name__ == "__main__":
    main()
