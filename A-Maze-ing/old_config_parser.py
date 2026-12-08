class ConfigError(Exception):
    pass

def parse_config(filename: str) -> dict[str, str]:
    """
    Parses a configuration file and converts its contents into a dictionary.

    The function reads a file line by line, strips whitespace, and splits
    each line on the '=' character to extract key-value pairs.

    Example file format:
        HEIGHT = 12
        WIDTH = 80
        PERFECT = true

    Args:
        filename (str): The path to the configuration file to parse.

    Returns:
        dict: A dictionary containing the key-value pairs extracted from the file.
              Example: {'HEIGHT': '12', 'WIDTH': '80', 'PERFECT': 'true'}

    Raises:
        FileNotFoundError: If the specified file does not exist.
        ValueError: If a line does not follow the 'key=value' format.
    """
    try:
        result = {}
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                try:
                    key, value = line.split("=", 1)
                    result[key.strip()] = value.strip()
                except ValueError:
                    raise ValueError(f"{line} is not valid")
    except FileNotFoundError:
        raise FileNotFoundError("File not found or wrong name")
    return result


def validate_config(config_dict: dict[str, str]) -> dict:
    #Valide et convertit les types
    list_validate = ["WIDTH", "HEIGHT", "ENTRY", "EXIT", "PERFECT", "OUTPUT_FILE"]
    result = {}

    for element in list_validate:
        if element not in config_dict:
            raise ValueError(f"{element} is missing")


    try:
        width = int(config_dict["WIDTH"])
        height = int(config_dict["HEIGHT"])
    except ValueError:
        raise ValueError("HEIGHT or WIDTH is not int")

    if width <= 0:
        raise ValueError("WIDTH is under or equals at 0")
    else:
        result["WIDTH"] = width

    if height <= 0:
        raise ValueError("HEIGHT is under or equals at 0")
    else:
        result["HEIGHT"] = height


    try:
        entry_x, entry_y = tuple(map(int, config_dict["ENTRY"].split(",")))
    except ValueError:
        raise ValueError(f"\"{config_dict["ENTRY"]}\" ENTRY value is not int, or is in a bad format")
    

    if 0 <= entry_x < width and 0 <= entry_y < height:
        result["ENTRY"] = (entry_x, entry_y)
    else:
        raise ValueError("ENTRY is output of maze")

    try:
        exit_x, exit_y = tuple(map(int, config_dict["EXIT"].split(",")))
    except ValueError:
        raise ValueError(f"\"{config_dict["EXIT"]}\" EXIT value is not int, or is in a bad format")

    if 0 <= exit_x < width and 0 <= exit_y < height:
        if exit_x == entry_x and exit_y == entry_y:
            raise ValueError("ENTRY abd EXIT must be different")
        result["EXIT"] = (exit_x, exit_y)
    else:
        raise ValueError("EXIT is output of maze")

    if config_dict["PERFECT"] == "True":
        result["PERFECT"] = True
    elif config_dict["PERFECT"] == "False":
        result["PERFECT"] = False
    else:
        raise ValueError(f"{config_dict["PERFECT"]} is not a True or False")

    try:
        result["OUTPUT_FILE"] = str(config_dict["OUTPUT_FILE"])
        test = open(str(result["OUTPUT_FILE"]), "w")
        test.close()
    except FileNotFoundError:
        raise FileNotFoundError(f"you can't called this OUTPUT_FILE \"{config_dict["OUTPUT_FILE"]}\"")
    return result