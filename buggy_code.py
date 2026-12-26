import ast
from typing import Any

def run_command(expression: str, output_path: str = "output.txt") -> Any:
    """Safely evaluate a Python literal expression and write the result to a file."""
    try:
        result = ast.literal_eval(expression)
    except (ValueError, SyntaxError) as e:
        raise ValueError(f"Invalid expression: {e}") from e

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(str(result))

    return result
