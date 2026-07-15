from fastapi import APIRouter
from backend.services.rag import rag_search
from backend.models.project import Project


router = APIRouter(tags=["Recommendation"])


@router.get("/recommend", response_model=list[Project])
def recommend(query: str):
    return rag_search(query)