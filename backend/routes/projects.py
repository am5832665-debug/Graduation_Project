from fastapi import APIRouter
from backend.services.retriever import get_project_by_id
from backend.models.project import Project

router = APIRouter(tags=["Projects"])


@router.get("/project/{project_id}", response_model=Project)
def project_details(project_id: int):
    project = get_project_by_id(project_id)

    if project is None:
        return {"error": "Project not found"}

    return project