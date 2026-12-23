"""Core logic for the Student Task Manager."""


class TaskManager:
    """Keeps a list of tasks, each with an id, a title and a completed flag."""

    def __init__(self, tasks=None):
        self.tasks = tasks if tasks is not None else []

    def add_task(self, title):
        """Create a task and return it."""
        task = {"id": len(self.tasks) + 1, "title": title, "completed": False}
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
        """Mark a task as completed and return it."""
        task = self.find_task(task_id)
        if task is not None:
            task["completed"] = True
        return task

    def delete_task(self, task_id):
        """Remove the task with this id and return it. Raises ValueError if missing."""
        task = self.find_task(task_id)
        if task is None:
            raise ValueError(f"No task with id {task_id}.")
        self.tasks.remove(task)
        return task
