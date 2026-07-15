from backend.services.embedding import create_embedding
from backend.vectorstore.chroma_db import search_projects

query = "Natural Language Processing using Transformers"

embedding = create_embedding(query)

results = search_projects(embedding)

print(results)