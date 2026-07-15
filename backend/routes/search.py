from fastapi import APIRouter
from backend.services.retriever import load_projects, search_projects
from backend.models.project import Project

router = APIRouter(tags=["Search"])


@router.get("/projects", response_model=list[Project])
def get_projects():
    return load_projects()


@router.get("/search", response_model=list[Project])
def search(query: str):
    return search_projects(query)