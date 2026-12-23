"""Console menu for the Student Task Manager."""

from storage import load_tasks, save_tasks
from task_manager import TaskManager

MENU = """
Student Task Manager
1. Add task
2. Show tasks
3. Complete task
4. Delete task
0. Exit"""


def show_tasks(manager):
    tasks = manager.list_tasks()
    if not tasks:
        print("No tasks yet.")
        return
    for task in tasks:
        mark = "x" if task["completed"] else " "
        print(f"[{mark}] {task['id']}. {task['title']}")


def add_task(manager):
    task = manager.add_task(input("Task title: "))
    print(f"Added task {task['id']}: {task['title']}")


def read_task_id(prompt):
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError("Please enter a task id as a whole number.") from None


def complete_task(manager):
    task_id = read_task_id("Id of the task to complete: ")
    task = manager.complete_task(task_id)
    print(f"Completed task {task_id}: {task['title']}")


def delete_task(manager):
    task_id = read_task_id("Id of the task to delete: ")
    if input(f"Delete task {task_id}? (y/n): ").strip().lower() != "y":
        print("Nothing deleted.")
        return
    task = manager.delete_task(task_id)
    print(f"Deleted task {task_id}: {task['title']}")


def main():
    manager = TaskManager(load_tasks())
    actions = {"1": add_task, "2": show_tasks, "3": complete_task, "4": delete_task}
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid option, please try again.")
            continue
        try:
            action(manager)
            save_tasks(manager.tasks)
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
