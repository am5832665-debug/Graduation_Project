from backend.repository.project_repository import get_all_projects


def load_projects():
    return get_all_projects()


def search_projects(query: str):
    projects = load_projects()

    results = []

    for project in projects:
        if (
            query.lower() in project["title"].lower()
            or query.lower() in project["category"].lower()
        ):
            results.append(project)

    return results


def get_project_by_id(project_id: int):
    projects = load_projects()

    for project in projects:
        if project["id"] == project_id:
            return project

    return None