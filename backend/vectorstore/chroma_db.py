import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="projects"
)


def add_project(project, embedding):
    collection.add(
        ids=[str(project["id"])],
        embeddings=[embedding],
        documents=[project["title"]],
        metadatas=[
            {
                "category": project["category"],
                "difficulty": project["difficulty"],
            }
        ],
    )


def search_projects(query_embedding, n_results=3):
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
    )