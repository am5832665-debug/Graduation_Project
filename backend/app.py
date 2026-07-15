from fastapi import FastAPI

from backend.routes.search import router as search_router
from backend.routes.projects import router as projects_router
from backend.routes.recommendations import router as recommendations_router
from backend.routes.recommend import router as recommend_router
from backend.routes.rag import router as rag_router


app = FastAPI(
    title="Graduation Project API"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Graduation Project API"
    }


app.include_router(search_router)
app.include_router(projects_router)
app.include_router(recommendations_router)
app.include_router(recommend_router)
app.include_router(rag_router)