from fastapi import APIRouter
from app.models import PipelinePayload
from app.utils import is_dag

router = APIRouter()

@router.post("/pipelines/parse")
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