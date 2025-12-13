from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from collections import defaultdict, deque

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Node(BaseModel):
    id: str


class Edge(BaseModel):
    source: str
    target: str


class PipelinePayload(BaseModel):
    nodes: List[Node]
    edges: List[Edge]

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


@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

@app.post("/pipelines/parse")
def parse_pipeline(payload: PipelinePayload):
    node_ids = [node.id for node in payload.nodes]
    edge_pairs = [(edge.source, edge.target) for edge in payload.edges]
    return {
        "success": True,
        "data": {
        "num_nodes": len(node_ids),
        "num_edges": len(edge_pairs),
        "is_dag": is_dag(node_ids, edge_pairs)
        }
    }


    