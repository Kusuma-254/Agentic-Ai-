import ast
import operator
import os
import re
from pathlib import Path

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

def web_search(query, max_results=5):
    """Search the web using DuckDuckGo."""
    try:
        from ddgs import DDGS
    except ImportError:
        raise RuntimeError("Web search package is missing. Install dependencies using: pip install -r requirements.txt")

    query = str(query).strip()
    if not query:
        raise ValueError("Search query cannot be empty.")
    max_results = max(1, min(int(max_results), 8))
    results = []
    with DDGS() as ddgs:
        for item in ddgs.text(query, max_results=max_results):
            results.append({
                "title": item.get("title", ""),
                "url": item.get("href", ""),
                "snippet": item.get("body", "")
            })
    return {"query": query, "results": results}

_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

def _safe_eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPERATORS:
        left, right = _safe_eval(node.left), _safe_eval(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent is too large.")
        return _ALLOWED_OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](_safe_eval(node.operand))
    raise ValueError("Only basic arithmetic expressions are allowed.")

def calculate(expression):
    if len(str(expression)) > 200:
        raise ValueError("Expression is too long.")
    tree = ast.parse(str(expression), mode="eval")
    result = _safe_eval(tree.body)
    return {"expression": expression, "result": result}

def write_report(filename, content):
    """Write a text or Markdown report inside outputs/."""
    safe_name = re.sub(r"[^A-Za-z0-9_.-]", "_", str(filename)).strip("._")
    if not safe_name:
        safe_name = "agent_report.md"
    if not safe_name.lower().endswith((".md", ".txt")):
        safe_name += ".md"
    path = (OUTPUT_DIR / safe_name).resolve()
    if OUTPUT_DIR.resolve() not in path.parents:
        raise ValueError("Invalid output path.")
    path.write_text(str(content), encoding="utf-8")
    return {"status": "saved", "file": str(path), "characters": len(str(content))}

TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for current or requested information. Use results as research leads and include their URLs in the answer.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "A focused search query"},
                    "max_results": {"type": "integer", "minimum": 1, "maximum": 8}
                },
                "required": ["query"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Evaluate a basic arithmetic expression safely.",
            "parameters": {
                "type": "object",
                "properties": {"expression": {"type": "string"}},
                "required": ["expression"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_report",
            "description": "Save a report as a Markdown or text file in the project's outputs folder.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["filename", "content"],
                "additionalProperties": False
            }
        }
    }
]

def run_tool(name, arguments):
    tool_map = {
        "web_search": web_search,
        "calculate": calculate,
        "write_report": write_report
    }
    if name not in tool_map:
        raise ValueError(f"Unknown tool: {name}")
    return tool_map[name](**arguments)
