import json

DATA_FILE = "data/dummy.json"


def get_all_projects():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)