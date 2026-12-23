# User guide

Start the app from the project folder:

```bash
python main.py
```

You will see this menu. Type a number and press Enter.

```
Student Task Manager
1. Add task
2. Show tasks
3. Complete task
4. Delete task
0. Exit
```

## Add a task

Choose `1` and type a title of up to 100 characters. The app shows the id of the new task.

```
Task title: Finish lab report
Added task 1: Finish lab report
```

## Show tasks

Choose `2`. Completed tasks have an `x` in the brackets. The number after the brackets is the task id.

```
[x] 1. Finish lab report
[ ] 2. Read chapter 3
```

## Complete a task

Choose `3` and type the task id.

## Delete a task

Choose `4`, type the task id, then type `y` to confirm. Any other answer keeps the task. Deleting cannot be undone.

## Messages

| Message | What to do |
|---|---|
| Task title cannot be empty. | Type a title with at least one character |
| Task title cannot be longer than 100 characters. | Shorten the title |
| Please enter a task id as a whole number. | Type the id shown in the task list, such as `2` |
| No task with id 9. | Choose `2` to check the ids |
| Task 1 is already completed. | Nothing, the task is already done |

## Where tasks are saved

Tasks are saved in `tasks.json` in the folder you start the app from. To start with an empty list, close the app and delete that file.
