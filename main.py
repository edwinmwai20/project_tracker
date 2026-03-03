import argparse
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import save, load

users = load()

parser = argparse.ArgumentParser()
sub = parser.add_subparsers(dest="command")

add_user = sub.add_parser("add-user")
add_user.add_argument("name")
add_user.add_argument("email")

list_users = sub.add_parser("list-users")

add_project = sub.add_parser("add-project")
add_project.add_argument("email")
add_project.add_argument("title")
add_project.add_argument("description")
add_project.add_argument("due_date")

add_task = sub.add_parser("add-task")
add_task.add_argument("email")
add_task.add_argument("project_title")
add_task.add_argument("task_title")

complete_task = sub.add_parser("complete-task")
complete_task.add_argument("email")
complete_task.add_argument("project_title")
complete_task.add_argument("task_title")

args = parser.parse_args()

if args.command == "add-user":
    users.append(User(args.name, args.email))
    save(users)
    print("User added")

elif args.command == "list-users":
    for user in users:
        print(user.name, "-", user.email)

elif args.command == "add-project":
    for user in users:
        if user.email == args.email:
            user.projects.append(
                Project(args.title, args.description, args.due_date)
            )
            save(users)
            print("Project added")

elif args.command == "add-task":
    for user in users:
        if user.email == args.email:
            for project in user.projects:
                if project.title == args.project_title:
                    project.tasks.append(Task(args.task_title))
                    save(users)
                    print("Task added")

elif args.command == "complete-task":
    for user in users:
        if user.email == args.email:
            for project in user.projects:
                if project.title == args.project_title:
                    for task in project.tasks:
                        if task.title == args.task_title:
                            task.status = "Completed"
                            save(users)
                            print("Task completed")