"""Core logic for the Student Task Manager."""

MAX_TITLE_LENGTH = 100


class TaskManager:
    """Keeps a list of tasks, each with an id, a title and a completed flag."""

    def __init__(self, tasks=None):
        self.tasks = tasks if tasks is not None else []

    def add_task(self, title):
        """Create a task and return it. Raises ValueError for an empty title."""
        title = title.strip()
        if not title:
            raise ValueError("Task title cannot be empty.")
        if len(title) > MAX_TITLE_LENGTH:
            raise ValueError(
                f"Task title cannot be longer than {MAX_TITLE_LENGTH} characters."
            )
        next_id = max((task["id"] for task in self.tasks), default=0) + 1
        task = {"id": next_id, "title": title, "completed": False}
        self.tasks.append(task)
        return task

    def list_tasks(self):
        """Return all tasks in the order they were added."""
        return list(self.tasks)

    def find_task(self, task_id):
        """Return the task with this id, or None if there is none."""
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None

    def complete_task(self, task_id):
        """Mark a task as completed and return it. Raises ValueError if missing."""
        task = self.find_task(task_id)
        if task is None:
            raise ValueError(f"No task with id {task_id}.")
        if task["completed"]:
            raise ValueError(f"Task {task_id} is already completed.")
        task["completed"] = True
        return task

    def delete_task(self, task_id):
        """Remove the task with this id and return it. Raises ValueError if missing."""
        task = self.find_task(task_id)
        if task is None:
            raise ValueError(f"No task with id {task_id}.")
        self.tasks.remove(task)
        return task
