import os
import ast
import json

REFERENCE_FILE = "code_reference.json"

def scan_file(path):
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read())

    items = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            items.append({"type": "function", "name": node.name})
        elif isinstance(node, ast.ClassDef):
            items.append({"type": "class", "name": node.name})
    return items

def build_reference_index():
    reference = {}

    for root, _, files in os.walk("app"):
        for file in files:
            if file.endswith(".py"):
                path = os.path.join(root, file)
                reference[path] = scan_file(path)

    with open(REFERENCE_FILE, "w") as f:
        json.dump(reference, f, indent=2)

def get_reference():
    if not os.path.exists(REFERENCE_FILE):
        build_reference_index()
    with open(REFERENCE_FILE, "r") as f:
        return json.load(f)
