from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    for i in dark_spell_allowed_ingredients():
        if ingredients == i:
            return "VALID"
    return "INVALID"
