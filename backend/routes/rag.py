from fastapi import APIRouter
from backend.services.rag import rag_answer

router = APIRouter(tags=["RAG"])


@router.get("/rag")
def rag(query: str):
    return rag_answer(query)