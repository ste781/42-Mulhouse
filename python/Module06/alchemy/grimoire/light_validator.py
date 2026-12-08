def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients
    for i in light_spell_allowed_ingredients():
        if ingredients == i:
            return "VALID"
    return "INVALID"
