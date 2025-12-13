from pydantic import BaseModel
from typing import List

class Node(BaseModel):
    id: str


class Edge(BaseModel):
    source: str
    target: str


class PipelinePayload(BaseModel):
    nodes: List[Node]
    edges: List[Edge]
