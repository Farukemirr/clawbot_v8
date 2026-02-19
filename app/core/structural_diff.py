import ast


class StructuralDiff:

    @staticmethod
    def compare(old_code: str, new_code: str):
        try:
            old_tree = ast.dump(ast.parse(old_code))
            new_tree = ast.dump(ast.parse(new_code))

            return {
                "changed": old_tree != new_tree,
                "similarity": StructuralDiff._similarity(old_tree, new_tree),
            }
        except Exception:
            return {"changed": True, "similarity": 0}

    @staticmethod
    def _similarity(a, b):
        return 1 - (abs(len(a) - len(b)) / max(len(a), len(b), 1))
