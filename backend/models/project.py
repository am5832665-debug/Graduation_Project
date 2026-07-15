from pydantic import BaseModel

class Project(BaseModel):

    id: int

    title: str

    category: str

    difficulty: str

    github: str

    paper: str

    dataset: str

    model: str

    readme: str

    improvements: list[str]

    roadmap: list[str]