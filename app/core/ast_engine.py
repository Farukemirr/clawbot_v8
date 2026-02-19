import ast
import os
from collections import defaultdict

PROJECT_ROOT = "app"


class ASTAnalyzer:

    def __init__(self):
        self.modules = {}
        self.import_graph = defaultdict(set)
        self.call_graph = defaultdict(set)

    def analyze(self):
        for root, _, files in os.walk(PROJECT_ROOT):
            for f in files:
                if f.endswith(".py"):
                    path = os.path.join(root, f)
                    self._analyze_file(path)

        return {
            "modules": self.modules,
            "import_graph": dict(self.import_graph),
            "call_graph": dict(self.call_graph),
        }

    def _analyze_file(self, path):
        try:
            with open(path, "r", encoding="utf-8") as file:
                tree = ast.parse(file.read())

            module_data = {
                "classes": [],
                "functions": [],
                "imports": [],
            }

            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    module_data["classes"].append(node.name)

                elif isinstance(node, ast.FunctionDef):
                    module_data["functions"].append(node.name)

                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        module_data["imports"].append(alias.name)
                        self.import_graph[path].add(alias.name)

                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        module_data["imports"].append(node.module)
                        self.import_graph[path].add(node.module)

                elif isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name):
                        self.call_graph[path].add(node.func.id)

            self.modules[path] = module_data

        except Exception:
            pass
