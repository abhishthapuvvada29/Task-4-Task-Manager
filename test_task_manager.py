
from task_manager import (
    add_task,
    load_tasks,
    list_tasks,
    complete_task,
    delete_task
)


def test_add_task(tmp_path):
    file = tmp_path / "tasks.json"

    task = add_task("Learn Python", "2026-12-01", file)

    assert task["title"] == "Learn Python"
    assert task["status"] == "pending"


def test_complete_task(tmp_path):
    file = tmp_path / "tasks.json"

    task = add_task("Study", "2026-12-02", file)

    assert complete_task(task["id"], file)

    tasks = load_tasks(file)
    assert tasks[0]["status"] == "completed"


def test_filter_by_status(tmp_path):
    file = tmp_path / "tasks.json"

    add_task("Task 1", "2026-12-01", file)
    task = add_task("Task 2", "2026-12-02", file)
    complete_task(task["id"], file)

    result = list_tasks(status="completed", file_path=file)

    assert len(result) == 1
    assert result[0]["title"] == "Task 2"


def test_filter_by_due_date(tmp_path):
    file = tmp_path / "tasks.json"

    add_task("Task 1", "2026-12-01", file)
    add_task("Task 2", "2026-12-05", file)

    result = list_tasks(due_date="2026-12-01", file_path=file)

    assert len(result) == 1


def test_delete_task(tmp_path):
    file = tmp_path / "tasks.json"

    task = add_task("Delete me", "2026-12-01", file)

    assert delete_task(task["id"], file)
    assert load_tasks(file) == []
