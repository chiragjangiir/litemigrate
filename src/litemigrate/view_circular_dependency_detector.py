from typing import Dict, List, Set


class ViewCircularDependencyDetector:
    @staticmethod
    def detect_cycles(graph: Dict[str, List[str]]) -> bool:
        visited: Set[str] = set()
        stack: Set[str] = set()

        def dfs(node: str) -> bool:
            visited.add(node)
            stack.add(node)
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    if dfs(neighbor):
                        return True
                elif neighbor in stack:
                    return True
            stack.remove(node)
            return False

        for n in graph:
            if n not in visited:
                if dfs(n):
                    return True
        return False
