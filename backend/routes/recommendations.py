from fastapi import APIRouter
from backend.services.recommendation import recommend_projects
from backend.models.project import Project


router = APIRouter(tags=["Recommendations"])


@router.get("/recommendations", response_model=list[Project])
def get_recommendations(
    category: str = None,
    difficulty: str = None
):
    return recommend_projects(category, difficulty)