import json
from typing import Literal, Type, TypeVar
from pydantic import BaseModel, ValidationError


class ValueDef(BaseModel):
    type: Literal["string", "number", "boolean", "char", "float", "integer"]

    def verify(self, text: str) -> bool:
        if any(stop_char in text for stop_char in [" ", "\t", "."]):
            return True
        if self.type == "boolean":
            return "True" in text or "False" in text or "true" in text.lower(
            ) or "false" in text.lower()
        elif self.type == "char":
            return len(text.strip()) <= 1
        elif self.type == "string":
            return True
        else:
            for char in text.strip():
                if self.type in ["number", "integer"]:
                    if not (char.isdecimal() or char == "-"):
                        return False
                if self.type == "float":
                    if not (char.isdecimal() or char in ["-", "."]):
                        return False
        return True


class PromptTest(BaseModel):
    prompt: str


class FunctionDef(BaseModel):
    name: str
    description: str
    parameters: dict[str, ValueDef]
    returns: ValueDef


T = TypeVar('T', PromptTest, FunctionDef)


def load_class(
    filepath: str, name_class: Type[T]
) -> list[T] | None:
    """
    Ouvre le fichier JSON en toute sécurité, parse le contenu et
    retourne une liste d'objets name_class validés par Pydantic.
    """
    list_final: list[T] = []
    try:
        with open(filepath, "r") as txt:
            raw_data = json.load(txt)
            list_final = [name_class(**element) for element in raw_data]
    except ValidationError:
        print("Erreur : Le contenu du JSON ne respecte pas le format attendu.")
        return None
    except json.JSONDecodeError:
        print("Erreur de syntaxe JSON")
        return None
    except (FileNotFoundError, IsADirectoryError, PermissionError, OSError):
        print("Erreur : Impossible d'accéder au fichier.")
        return None
    return list_final
