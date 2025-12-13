from typing import List
from collections import defaultdict, deque

def is_dag(nodes: List[str], edges: List[tuple[str, str]]) -> bool:
    graph = defaultdict(list)
    in_degree = {node: 0 for node in nodes}

    for src, tgt in edges:
        graph[src].append(tgt)
        in_degree[tgt] += 1

    queue = deque([n for n in nodes if in_degree[n] == 0])
    visited = 0

    while queue:
        node = queue.popleft()
        visited += 1

        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return visited == len(nodes)