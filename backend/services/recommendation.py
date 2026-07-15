from backend.services.retriever import load_projects


def recommend_projects(category: str = None, difficulty: str = None):
    projects = load_projects()

    results = []

    for project in projects:
        match = True

        if category:
            if project["category"].lower() != category.lower():
                match = False

        if difficulty:
            if project["difficulty"].lower() != difficulty.lower():
                match = False

        if match:
            results.append(project)

    return results