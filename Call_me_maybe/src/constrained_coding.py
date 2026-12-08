import json
from numpy import argsort
from .loaders import FunctionDef
from llm_sdk import Small_LLM_Model  # type: ignore[attr-defined]


class Prompt():
    function: str = ""

    @classmethod
    def prompt_assignement(cls, functions: list[FunctionDef]) -> None:
        cls.function = f"""Choose a function name from the following list:
{[{"name": f.name, "description": f.description,
            "parameters": f.parameters} for f in functions]}
Rules: You must reply ONLY with the exact function name. No explanation.
If no match, reply exactly "nothing".

Example 1:
Request: What is the sum of 15 and 18
Answer: fn_add_numbers

Example 2:
Request: swap betwen function_a and hello
Answer: fn_swap
Request: """


def decoding_function_name(
    prompt: str, functions: list[FunctionDef],
    model: Small_LLM_Model, max_token: int
) -> tuple[FunctionDef | str, int]:
    find_function = ""
    while find_function not in [
        function.name for function in functions
    ] and max_token > 0:
        all_token = argsort(model.get_logits_from_input_ids(
            model.encode(prompt + "Answer: " + find_function).tolist()[0])
        )[::-1]
        find_token_valid = False
        for token in all_token:
            test_token = model.decode(token).strip()
            if test_token == "" or test_token == "\n":
                continue
            for function in functions:
                if function.name.startswith(find_function + test_token):
                    find_function += test_token
                    find_token_valid = True
                    break
            if find_token_valid:
                break
        if max_token == 0 or not find_token_valid:
            print("max token has be reach")
            return ("Nothing", max_token)
        max_token -= 1
    return (next((
        function for function in functions if function.name == find_function
    ), "Nothing"), max_token)


def decoding_function_parameters(
    prompt: str, function: FunctionDef,
    model: Small_LLM_Model, max_token: int
) -> tuple[dict[str, str | int | float] | str, int]:
    parameters: dict[str, str | int | float] = {}
    for name_set in list(function.parameters):
        parameters[name_set] = ""
    for name_set in list(function.parameters):
        is_over = False
        while not is_over and max_token > 0:
            built_params = "{"
            for k in list(function.parameters):
                if parameters[k] != "" and k != name_set:
                    built_params += f'"{k}": "{parameters[k]}", '
            built_params += f'"{name_set}": "{parameters[name_set]}'
            context = 'Here the prompt :\n' + f"{prompt}\nParameters: {
                built_params
            }"
            all_token = argsort(model.get_logits_from_input_ids(model.encode(
                context
            ).tolist()[0]))[::-1]
            for token in all_token:
                test_token = model.decode(token)
                if '"' in test_token:
                    piece = test_token.split('"')[0]
                    if function.parameters[name_set].verify(
                        str(parameters[name_set]) + piece
                    ):
                        parameters[name_set] = str(parameters[name_set])+piece
                        is_over = True
                        break
                elif function.parameters[name_set].verify(
                    str(parameters[name_set]) + test_token
                ):
                    parameters[name_set] = str(parameters[name_set])+test_token
                    break
            max_token -= 1
        if max_token == 0 or parameters[name_set] == "":
            print("max token has been reached")
            return ("Nothing", max_token)
        if function.parameters[name_set].type in [
            "number", "float", "integer"
        ]:
            val_str = str(parameters[name_set]).strip('"')
            parameters[name_set] = int(
                val_str
            ) if function.parameters[name_set].type == "integer" else float(
                val_str
            )
        try:
            json.loads(json.dumps(parameters))
        except (TypeError, ValueError):
            return ("Nothing", max_token)
    return (parameters, max_token)
