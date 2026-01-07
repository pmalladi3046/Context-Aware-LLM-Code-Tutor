from typing import Dict, Any
import json


def call_q(code: str, language: str) -> Dict[str, Any]:
    """
    Amazon Q client (stub).
    Expected to return structured code analysis as JSON.
    """
    # In real version:
    # - send code + language
    # - receive structured semantic analysis
    return {
        "source": "amazon_q_stub",
        "semantic_issues": [],
        "complexity_notes": [],
        "style_warnings": [],
    }


def call_claude(code: str, analysis: dict) -> dict:
    lines = code.strip().split("\n")
    function_count = len(analysis["functions"])

    summary = (
        f"This code contains {function_count} function(s) and "
        f"{len(lines)} lines of logic. It performs conditional and/or iterative "
        f"operations based on its structure."
    )

    issues = []
    if analysis["metrics"]["returns"] == 0:
        issues.append("The function does not return a value, limiting reuse.")
    if analysis["metrics"]["conditionals"] > 3:
        issues.append("Complex conditional logic may hide edge cases.")

    improvements = [
        "Add type hints to clarify expected inputs and outputs.",
        "Refactor complex logic into helper functions where appropriate."
    ]

    quiz = {
        "question": "Why might returning values be preferable to printing them?",
        "answer": "Returning values improves testability and composability."
    }

    return {
        "summary": summary,
        "issues": issues,
        "improvements": improvements,
        "quiz": quiz
    }