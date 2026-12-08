from pathlib import Path

ConfigValue = bool | int | float | tuple[int, ...] | str


def _cast_value(value: str) -> ConfigValue:
    """Cast une valeur string vers son type Python approprié."""
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        pass
    if "," in value:
        try:
            parts = [int(v.strip()) for v in value.split(",")]
            return tuple(parts)
        except ValueError:
            pass
    return value


def parse_config(filepath: str) -> dict[str, ConfigValue]:
    """Lit et parse un fichier de config. Retourne {} si invalide."""
    config: dict[str, ConfigValue] = {}
    path = Path(filepath)
    if not path.exists():
        print(f"[ERREUR] Fichier introuvable : {filepath}")
        return {}
    with open(path, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"[ERREUR] Ligne {line_number} invalide : {line!r}")
                return {}
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip()
            if not key:
                print(f"[ERREUR] Ligne {line_number} : clé vide")
                return {}
            config[key] = _cast_value(value)
    if not config.get("SEED"):
        config["SEED"] = 42
    return config


def val_conf(config: dict[str, ConfigValue], required_keys: list[str]) -> bool:
    """Valide la structure et les valeurs de la config."""
    if not config:
        print("[ERREUR] Config vide ou invalide")
        return False
    missing = [k for k in required_keys if k not in config]
    if missing:
        print(f"[ERREUR] Clefs manquante(s) : {missing}")
        return False
    errors = []
    width = config.get("WIDTH")
    height = config.get("HEIGHT")
    if not isinstance(width, int) or width <= 0:
        errors.append("WIDTH doit etre > 0")
    if not isinstance(height, int) or height <= 0:
        errors.append("HEIGHT doit etre > 0")
    if not isinstance(config["PERFECT"], bool):
        errors.append("PERFECT doit etre True ou False")
    if not isinstance(width, int) or not isinstance(height, int):
        for e in errors:
            print(f"[ERREUR] {e}")
        return False
    w: int = width
    h: int = height
    for key in ("ENTRY", "EXIT"):
        coord = config.get(key)
        if not isinstance(coord, tuple) or len(coord) != 2:
            errors.append(f"{key} doit etre une coordonnee X,Y")
        else:
            x, y = coord
            if not (0 <= x < w and 0 <= y < h):
                errors.append(f"{key}={coord} hors des bornes ({w}x{h})")
    if config.get("ENTRY") == config.get("EXIT"):
        errors.append("ENTRY X,Y == EXIT X,Y")
    if errors:
        for e in errors:
            print(f"[ERREUR] {e}")
        return False
    return True
