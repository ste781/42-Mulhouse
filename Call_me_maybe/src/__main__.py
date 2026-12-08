import argparse
import sys
import os
from json import dump
from pathlib import Path
from llm_sdk import Small_LLM_Model  # type: ignore[attr-defined]
from .loaders import load_class, FunctionDef, PromptTest
from .constrained_coding import (
    decoding_function_name, decoding_function_parameters, Prompt
)


def parser() -> tuple[list[PromptTest], list[FunctionDef], str]:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-f", "--functions_definition",
        default="data/input/functions_definition.json"
    )
    parser.add_argument(
        "-i", "--input", default="data/input/function_calling_tests.json"
    )
    parser.add_argument(
        "-o", "--output", default="data/output/function_calls.json"
    )
    args = parser.parse_args()
    functions: list[FunctionDef] | None = load_class(
        args.functions_definition, FunctionDef
    )
    prompts: list[PromptTest] | None = load_class(
        args.input, PromptTest
    )
    if not functions or not prompts:
        sys.exit(1)
    Prompt.prompt_assignement(functions)
    return prompts, functions, args.output


def process_prompt_with_llm(
    prompt: str, functions: list[FunctionDef],
    model: Small_LLM_Model, max_token: int = 150
) -> str | dict[str, str | dict[str, int | str | float]]:
    function, max_token = decoding_function_name(
        Prompt.function + prompt, functions, model, max_token
    )
    if max_token == 0 or isinstance(function, str):
        raise Exception("Max token or function has been wrong")
    parameters, max_token = decoding_function_parameters(
        prompt, function, model, max_token
    )
    if max_token == 0 or isinstance(parameters, str):
        raise Exception("Max token or parameters has been wrong")
    return {"prompt": prompt, "name": function.name, "parameters": parameters}


def write_json(target_path: str, target_file: str, data: list[
        dict[str, str | dict[str, int | str | float]]
]) -> None:
    if not os.path.exists(target_path):
        try:
            os.makedirs(target_path)
        except Exception as e:
            print(e)
            raise
    with open(os.path.join(target_path, target_file), 'w') as f:
        dump(data, f, indent=4, ensure_ascii=False)


def main() -> None:
    prompts, functions, output_file = parser()
    model: Small_LLM_Model = Small_LLM_Model()
    result = []
    for p in prompts:
        try:
            if p.prompt == "" or not p.prompt:
                raise Exception("your prompt it's nothing seriously")
            test = process_prompt_with_llm(p.prompt, functions, model)
            result.append(test) if isinstance(test, dict) else print(
                {p.prompt: None}
            )
        except Exception as e:
            print(f'"{p.prompt}" has failed error: {e}')
    q: Path = Path(output_file)
    try:
        write_json(str(Path.cwd() / q.parent), str(q.name), result)
    except Exception as e:
        print("Warning: ", e)


if __name__ == "__main__":
    main()
