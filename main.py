"""Console menu for the Student Task Manager."""

from task_manager import TaskManager

MENU = """
Student Task Manager
1. Add task
2. Show tasks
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


def main():
    manager = TaskManager()
    actions = {"1": add_task, "2": show_tasks}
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
        action(manager)


if __name__ == "__main__":
    main()
