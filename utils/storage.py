import json
import os
from models.user import User
from models.project import Project
from models.task import Task

FILE = "data/data.json"

def save(users):
    data = []
    for user in users:
        data.append(user.to_dict())

    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def load():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        data = json.load(f)

    users = []

    for u in data:
        user = User(u["name"], u["email"])

        for p in u["projects"]:
            project = Project(p["title"], p["description"], p["due_date"])

            for t in p["tasks"]:
                task = Task(t["title"])
                task.status = t["status"]
                project.tasks.append(task)

            user.projects.append(project)

        users.append(user)

    return users