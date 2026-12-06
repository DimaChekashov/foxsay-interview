from typing import List
from collections import defaultdict


def calc_equation(
    equations: List[List[str]],
    values: List[float],
    queries: List[List[str]],
) -> List[float]:
    graph = defaultdict(dict)

    for (a, b), val in zip(equations, values):
        graph[a][b] = val
        graph[b][a] = 1.0 / val

    def dfs(src: str, dst: str, visited: set) -> float:
        if src not in graph or dst not in graph:
            return -1.0
        if src == dst:
            return 1.0

        visited.add(src)

        for neighbor, val in graph[src].items():
            if neighbor not in visited:
                result = dfs(neighbor, dst, visited)
                if result != -1.0:
                    return result * val

        return -1.0

    return [dfs(a, b, set()) for a, b in queries]