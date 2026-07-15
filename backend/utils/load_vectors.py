from backend.services.retriever import load_projects
from backend.services.embedding import create_embedding
from backend.vectorstore.chroma_db import add_project

projects = load_projects()

for project in projects:
    embedding = create_embedding(project["title"])
    add_project(project, embedding)

print("All projects added successfully!")