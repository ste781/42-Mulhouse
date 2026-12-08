*This project has been created as part of the 42 curriculum by <snannett>snannett.*

# Call me maybe — function calling

## Description
This project aims to transform natural language requests into structured, executable function calls. The primary goal is to take a prompt (e.g., "What is the sum of 2 and 3?") and output a precisely formatted JSON containing the appropriate function name (e.g., `fn_add_numbers`) and its corresponding parameters (e.g., `a = 2.0`, `b = 3.0`), rather than providing a direct conversational answer.

This is achieved using the **Qwen/Qwen3-0.6B** language model combined with a strictly constrained decoding mechanism. The constrained decoding acts as a filter that prevents the generation of any tokens that are incompatible with the expected function names or parameter schemas, ensuring 100% valid JSON outputs according to provided definitions.

## Instructions

### Prerequisites
- Python 3.10 or later
- `uv` package manager
- `numpy` and `pydantic` in the project environment
- The `llm_sdk` SDK provided by 42, exposing `Small_LLM_Model`
- The Qwen/Qwen3-0.6B model files, accessible locally or downloadable via the Hugging Face cache.

*Note on dependencies:* The subject allows `numpy` and `json`, requires Pydantic for validation, and explicitly forbids PyTorch, `transformers`, Hugging Face packages, `outlines`, `dspy`, and similar libraries in the final implementation.

### Installation
Clone the repository and install the dependencies using `uv`:
```bash
uv sync
```
A `.42.env` file is used to define cache and environment variables locally for the Makefile. **Do not expose any secret keys in this file.** The paths are tailored for 42 lab machines and should be adapted to your local setup if necessary.

### Compilation and Execution
You can use the provided `Makefile` shortcuts to manage the project:
```bash
make install   # Installs dependencies
make run       # Runs the program
make debug     # Runs the program under pdb
make lint      # Runs flake8 and mypy
make test      # Runs the test suite
make clean     # Cleans up cache and generated files
```

## Example Usage

To run the program manually with custom files, use the following command:

```bash
uv run python -m src \
  --functions_definition data/input/functions_definition.json \
  --input data/input/function_calling_tests.json \
  --output data/output/function_calls.json
```

**Input Data (Prompt):**
```json
[
  {"prompt": "What is the sum of 2 and 3?"}
]
```

**Output Data (Generated Result):**
The output will strictly be a JSON array containing the `prompt`, `name`, and `parameters`, without any conversational filler text:
```json
[
  {
    "prompt": "What is the sum of 2 and 3?",
    "name": "fn_add_numbers",
    "parameters": {"a": 2.0, "b": 3.0}
  }
]
```

## Algorithm Explanation
The program enforces strict constrained decoding at the token level during text generation:

1. **Context Initialization:** `loaders.py` loads the JSON files and validates them via Pydantic. The prompt is injected into a context that lists all available function definitions.
2. **Function Name Decoding (`decoding_function_name`):** The algorithm fetches the model's logits for the current sequence. It sorts the tokens by score and applies a prefix-matching filter. It only accepts a token if it extends at least one valid function name from the definitions. This loops until a full valid function name is generated.
3. **Parameters Decoding (`decoding_function_parameters`):** The process is repeated for the parameters. The algorithm progressively rebuilds a JSON fragment, checks the next possible tokens (logits), and only allows tokens that maintain valid JSON syntax and conform to the types required by the parameter schema (verified via `ValueDef.verify`).
4. **Final Assembly:** The verified name and parameters are bundled into a dictionary and written to the output file.

## Design Decisions
- **Pydantic for Validation:** Centralizes the validation of both the input schemas and the prompt structures, providing robust type checking before generation even begins.
- **Prefix-Filtering for Constraints:** Instead of letting the model generate freely and validating afterwards, function names and parameters are filtered *during* generation by matching token prefixes against allowed strings and types.
- **Configurable Paths:** The CLI uses `argparse` to allow entirely configurable input/output paths for flexibility during testing and evaluation.

## Performance Analysis
- **Accuracy:** The constrained decoding guarantees that the output will match the provided schema, eliminating hallucinations of non-existent functions or invalid parameter types. Syntactically, it guarantees 100% valid JSON output.
- **Speed:** The token-by-token constraint checking adds computational overhead. The complexity scales with the vocabulary size of the model and the number of available functions, as the code must iterate through high-scoring logits at every generation step to find an allowed token. 
- **Reliability:** File reading and validation errors are robustly caught by the loaders. However, execution reliability relies on the availability of the `llm_sdk` and the model weights. The system handles "Nothing" (unmatched/irrelevant) prompts by safely skipping them, though this may result in fewer output objects than input prompts.

## Challenges Faced
- **Strict Dependency Constraints vs. Provided Wrappers:** The subject strictly forbids libraries like `transformers` or PyTorch, yet the provided `llm_sdk` wrapper `__init__.py` relies on them. Resolving this contradiction required carefully isolating the generation logic to ensure the core solution relied only on allowed standard libraries and `numpy`.
- **Token Boundaries:** Models often chunk strings in unpredictable ways. Enforcing a strict schema token-by-token meant writing robust prefix-matching logic that could handle partial words and partial JSON syntax without prematurely rejecting a valid path.
- **Environment Discrepancies:** Testing locally required adapting the `.42.env` paths, as the required LLM weights and SDK structures are heavily tailored to the specific setup of the 42 cluster machines.

## Testing Strategy
The implementation was validated using a multi-tiered approach:
1. **Static Analysis:** `flake8` and `mypy` (`make lint` / `make lint-strict`) were used to ensure code quality and strict type hinting across the codebase.
2. **Schema Validation Tests:** All input JSON files (tests and definitions) were run against Pydantic models to ensure the base data was correctly parsed.
3. **Execution Verification:** The program was run against a suite of 11 varied prompts (via `make run`). The final `data/output/function_calls.json` was manually and programmatically verified to ensure it contained exactly 11 valid JSON objects, correct function names, and perfectly typed parameters without any conversational preamble.
4. **Edge Cases:** Future unit tests will specifically target `ValueDef.verify` to handle negative/decimal numbers, strings containing spaces, and malformed definitions.

## Resources
- **Python Documentation:** https://docs.python.org/3/
- **Pydantic:** https://docs.pydantic.dev/
- **NumPy:** https://numpy.org/doc/
- **JSON — RFC 8259:** https://www.rfc-editor.org/rfc/rfc8259
- **Hugging Face Qwen3:** https://huggingface.co/Qwen/Qwen3-0.6B
- **`uv` Documentation:** https://docs.astral.sh/uv/

### AI Usage
Artificial Intelligence (Large Language Models) was used during the development of this project for the following specific tasks:
- **Code Review:** Assisting in the proofreading of the code to identify potential edge cases in the constrained decoding algorithm.
- **JSON Schema Comparison:** Helping to quickly compare the generated output JSON structures against the target subject requirements.
- **Documentation:** Assisting in drafting and structuring this `README.md` to ensure all subject requirements were clearly and comprehensively addressed. AI was strictly used as a secondary assistant and reviewer; the core algorithm and logic were designed and implemented manually.