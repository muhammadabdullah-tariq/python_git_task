# Student Task Manager

[![Tests](https://github.com/muhammadabdullah-tariq/python_git_task/actions/workflows/tests.yml/badge.svg)](https://github.com/muhammadabdullah-tariq/python_git_task/actions/workflows/tests.yml)

Project status: Released (v1.0.0)

A Python console application for keeping track of student tasks.

## Features

- Add tasks. Empty titles and titles over 100 characters are rejected.
- Show all tasks and whether they are completed
- Mark a task as completed
- Delete a task by its id, with a confirmation step
- Tasks are saved in `tasks.json`, so they are still there next time you start the app.

## Setup

You need Python 3.8 or newer. There is nothing else to install.

```bash
git clone https://github.com/muhammadabdullah-tariq/python_git_task.git
cd python_git_task
```

## Usage

```bash
python main.py
```

Type the number of a menu option and press Enter. See the [user guide](docs/userguide.md) for each option.

## Tests

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the same command on every push to `main` and on every pull request to `main`.

## Project files

| File | Purpose |
|---|---|
| `main.py` | Console menu |
| `task_manager.py` | Adding, completing and deleting tasks |
| `storage.py` | Loading and saving `tasks.json` |
| `tests/` | Unit tests |
| `docs/userguide.md` | User guide |
| `docs/workflow.md` | Branches, merge conflict and test runs, with screenshots |

## License

[MIT](LICENSE)
