from backend.services.embedding import create_embedding
from backend.vectorstore.chroma_db import search_projects
from backend.services.llm import ask_llm


def retrieve_projects(query: str):
    """
    Search projects from vector database
    """

    query_embedding = create_embedding(query)

    results = search_projects(query_embedding)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    projects = []

    for doc, meta in zip(documents, metadatas):
        projects.append(
            {
                "title": doc,
                "category": meta["category"],
                "difficulty": meta["difficulty"],
            }
        )

    return projects



def rag_answer(query: str):
    """
    Full RAG pipeline
    """

    projects = retrieve_projects(query)

    context = "\n".join(
        [
            f"""
Project:
{p['title']}
Category:
{p['category']}
Difficulty:
{p['difficulty']}
"""
            for p in projects
        ]
    )

    prompt = f"""
You are a graduation project recommendation assistant.

Available projects:
{context}

User question:
{query}

Choose the best project from the available projects only.

Return your answer in this format:

Recommended Project:
Project Name

Category:
Category Name

Difficulty:
Difficulty Level

Reason:
Short explanation (2-3 sentences only).

Do not suggest projects that are not in the available projects.
Do not add information outside the provided context.
"""

    answer = ask_llm(prompt)

    return {
        "query": query,
        "projects": projects,
        "answer": answer,
    }



def rag_search(query: str):
    """
    Used by recommendation API
    """

    return retrieve_projects(query)



