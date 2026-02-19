import networkx as nx
from app.core.ast_engine import ASTAnalyzer


class DependencyGraph:

    def __init__(self):
        self.graph = nx.DiGraph()

    def build(self):
        analyzer = ASTAnalyzer()
        data = analyzer.analyze()

        for module, meta in data["modules"].items():
            self.graph.add_node(module)

            for dep in meta["imports"]:
                self.graph.add_edge(module, dep)

        return self.graph

    def detect_cycles(self):
        return list(nx.simple_cycles(self.graph))
