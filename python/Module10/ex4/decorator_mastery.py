from collections.abc import Callable
from functools import wraps
from time import sleep, time


def power_validator(min_power: int) -> Callable:
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            power = kwargs.get("power")
            if power is None:
                power = args[-1]
            if power < min_power:
                return "Insufficient power for this spell"
            return function(*args, **kwargs)
        return wrapper
    return decorator


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time()
        result = func(*args, **kwargs)
        print(f"Spell completed in {(time() - start):.3f} seconds")
        return result
    return wrapper


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        print("Spell casting failed after 3 attempts")
                        raise e
                    else:
                        print(
                            "Spell failed, retrying... (attempt "
                            f"{attempt + 1}/{max_attempts})"
                        )
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and name[0].isupper() and name.isalpha()

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


@retry_spell(max_attempts=3)
def sort_instable():
    raise Exception("Waaaaaaagh spelled !")


@spell_timer
def fireball() -> str:
    print("Casting fireball...")
    sleep(0.1)
    return "Result: Fireball cast!"


def main():
    print("Testing spell timer...")
    print(fireball())

    print("\nTesting retrying spell...")
    try:
        sort_instable()
    except Exception as e:
        print(e)

    Mage = MageGuild()
    print("\nTesting MageGuild...")
    print(Mage.validate_mage_name("Jean"))
    print(Mage.validate_mage_name("mean"))
    print(Mage.cast_spell("Lightning", 15))
    print(Mage.cast_spell("", 5))


if __name__ == "__main__":
    main()
