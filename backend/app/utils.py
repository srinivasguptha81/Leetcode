import json
import re


def build_prompt(request) -> str:
    examples_text = "\n".join(request.examples) if request.examples else "N/A"
    constraints_text = "\n".join(request.constraints) if request.constraints else "N/A"
    has_images = hasattr(request, "images") and len(request.images) > 0

    image_note = (
        f"\nNote: {len(request.images)} image(s) are attached. "
        "Analyze them carefully — they may show a tree, graph, grid, or example visualization "
        "that is essential to understanding the problem.\n"
    ) if has_images else ""

    return f"""
Problem Title: {request.title}
{image_note}
Problem Description:
{request.description}

Examples:
{examples_text}

Constraints:
{constraints_text}

Language: {request.language}

Provide the most optimal and correct solution. Make sure it handles all edge cases.
""".strip()


def parse_ai_response(raw: str) -> dict:
    # Step 1: Strip markdown fences
    cleaned = re.sub(r"```(?:json)?", "", raw).strip().strip("`").strip()

    # Step 2: Try direct JSON parse
    try:
        data = json.loads(cleaned)
        return _extract(data)
    except json.JSONDecodeError:
        pass

    # Step 3: Find JSON object anywhere in the string
    match = re.search(r'\{[\s\S]*\}', cleaned)
    if match:
        try:
            data = json.loads(match.group())
            return _extract(data)
        except json.JSONDecodeError:
            pass

    # Step 4: Last resort
    return {
        "code": raw.strip(),
        "explanation": "Could not parse structured response.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
    }


def _extract(data: dict) -> dict:
    return {
        "code": data.get("code", "").strip(),
        "explanation": data.get("explanation", ""),
        "time_complexity": data.get("time_complexity", "N/A"),
        "space_complexity": data.get("space_complexity", "N/A"),
    }