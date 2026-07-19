import ast
from pathlib import Path


class PythonParser:

    def parse(self, file_path: Path):

        tree = ast.parse(file_path.read_text(encoding="utf-8"))

        result = {
            "classes": [],
            "functions": [],
            "imports": []
        }

        for node in ast.walk(tree):

            if isinstance(node, ast.ClassDef):
                result["classes"].append(
                    {
                        "name": node.name,
                        "line": node.lineno
                    }
                )

            elif isinstance(node, ast.FunctionDef):
                result["functions"].append(
                    {
                        "name": node.name,
                        "line": node.lineno
                    }
                )

            elif isinstance(node, ast.Import):

                for alias in node.names:
                    result["imports"].append(alias.name)

            elif isinstance(node, ast.ImportFrom):

                module = node.module or ""

                result["imports"].append(module)

        return result