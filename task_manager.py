
import argparse
import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path("tasks.json")


def load_tasks(file_path=DATA_FILE):
    if not file_path.exists():
        return []

    with open(file_path, "r") as file:
        return json.load(file)


def save_tasks(tasks, file_path=DATA_FILE):
    with open(file_path, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(title, due_date, file_path=DATA_FILE):
    datetime.strptime(due_date, "%Y-%m-%d")

    tasks = load_tasks(file_path)

    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "due_date": due_date,
        "status": "pending"
    }

    tasks.append(task)
    save_tasks(tasks, file_path)
    return task


def list_tasks(status=None, due_date=None, file_path=DATA_FILE):
    tasks = load_tasks(file_path)

    if status:
        tasks = [t for t in tasks if t["status"] == status]

    if due_date:
        tasks = [t for t in tasks if t["due_date"] == due_date]

    return tasks


def complete_task(task_id, file_path=DATA_FILE):
    tasks = load_tasks(file_path)

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            save_tasks(tasks, file_path)
            return True

    return False


def delete_task(task_id, file_path=DATA_FILE):
    tasks = load_tasks(file_path)

    updated = [t for t in tasks if t["id"] != task_id]

    if len(updated) == len(tasks):
        return False

    save_tasks(updated, file_path)
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Command Line Task Manager"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("title")
    add_parser.add_argument("--due", required=True)

    list_parser = subparsers.add_parser("list")
    list_parser.add_argument(
        "--status",
        choices=["pending", "completed"]
    )
    list_parser.add_argument("--due")

    complete_parser = subparsers.add_parser("complete")
    complete_parser.add_argument("id", type=int)

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)

    args = parser.parse_args()

    try:
        if args.command == "add":
            task = add_task(args.title, args.due)
            print("Task added! ID:", task["id"])

        elif args.command == "list":
            if args.due:
                datetime.strptime(args.due, "%Y-%m-%d")

            tasks = list_tasks(args.status, args.due)

            if not tasks:
                print("No tasks found.")
            else:
                for task in tasks:
                    print(task)

        elif args.command == "complete":
            if complete_task(args.id):
                print("Task completed!")
            else:
                print("Task not found.")

        elif args.command == "delete":
            if delete_task(args.id):
                print("Task deleted!")
            else:
                print("Task not found.")

    except ValueError:
        parser.error("Invalid date. Use YYYY-MM-DD.")


if __name__ == "__main__":
    main()
