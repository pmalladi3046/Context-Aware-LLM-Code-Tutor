import ast

def analyze_python_code(code: str) -> dict:
    tree = ast.parse(code)

    functions = []
    loops = 0
    conditionals = 0
    returns = 0

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            functions.append(node.name)
        elif isinstance(node, (ast.For, ast.While)):
            loops += 1
        elif isinstance(node, ast.If):
            conditionals += 1
        elif isinstance(node, ast.Return):
            returns += 1

    smells = []
    if conditionals > 4:
        smells.append("High number of conditional branches may reduce readability.")
    if loops > 2:
        smells.append("Multiple loops detected — consider refactoring.")
    if returns == 0:
        smells.append("Function does not return a value; relies on side effects.")

    return {
        "functions": functions,
        "metrics": {
            "loops": loops,
            "conditionals": conditionals,
            "returns": returns
        },
        "code_smells": smells
    }