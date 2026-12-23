# Development workflow

## Branches

Each feature was built on its own branch and merged through a pull request.

| Branch | Change | Issue | Pull request |
|---|---|---|---|
| `feature/addtask` | Validate task titles | [#1](https://github.com/muhammadabdullah-tariq/python_git_task/issues/1) | [#6](https://github.com/muhammadabdullah-tariq/python_git_task/pull/6) |
| `feature/completetask` | Mark tasks as completed | [#2](https://github.com/muhammadabdullah-tariq/python_git_task/issues/2) | [#7](https://github.com/muhammadabdullah-tariq/python_git_task/pull/7) |
| `feature/deletetask` | Delete tasks by id | [#3](https://github.com/muhammadabdullah-tariq/python_git_task/issues/3) | [#8](https://github.com/muhammadabdullah-tariq/python_git_task/pull/8) |
| `feature/tests` | Unit tests and GitHub Actions | [#4](https://github.com/muhammadabdullah-tariq/python_git_task/issues/4) | [#9](https://github.com/muhammadabdullah-tariq/python_git_task/pull/9) |

The branches were compared with `git diff main...feature/addtask`, and the history was checked with `git log --graph --oneline --all`:

```
*   99d1a39 Merge pull request #8 from muhammadabdullah-tariq/feature/deletetask
|\  
| * c757dd7 Reuse read_task_id when deleting a task
| *   177494b Merge branch 'main' into feature/deletetask
| |\  
| |/  
|/|   
* |   8f555fe Merge pull request #7 from muhammadabdullah-tariq/feature/completetask
|\ \  
| * | 91833ba Show a clear message when the task id is not a number
| * | 661dd44 Report tasks that are already completed
| * | 68e1101 Raise an error when completing an unknown task
* | |   1b295e7 Merge pull request #6 from muhammadabdullah-tariq/feature/addtask
|\ \ \  
| * | | 730a473 Limit task titles to 100 characters
| * | | e0b6531 Reject empty and whitespace-only task titles
| |/ /  
* / / 5b3913e Replace Angular .gitignore with a Python one
|/ /  
| * d631128 Ask for confirmation before deleting a task
| * b7ecdbc Delete tasks by id instead of list position
|/  
* eb986ba Save tasks to a JSON file between runs
* c03e3ea Add basic complete and delete operations
* 0ba28bb Add console menu to add and display tasks
* 9920cae Add TaskManager class with add and list operations
* 6db33dd Initial commit
```

### Why branches are useful

- `main` keeps working while a feature is unfinished.
- Several features can be developed at the same time without getting in each other's way.
- Each change can be reviewed and tested before it is merged.
- A feature that does not work out can be dropped without touching `main`.

## Merge conflict

`docs/status-development` and `docs/status-testing` were both created from the commit that added "Project status: Planning". Each one changed that same line.

The first branch merged without a problem. Merging the second one stopped with a conflict:

![Conflict markers in README.md](screenshots/conflict-before.png)

**Cause:** both branches changed the same line in different ways. Git could not tell which version was wanted, so it left both in the file. The text between `<<<<<<< HEAD` and `=======` is the version on `main`. The text between `=======` and `>>>>>>>` is from the branch being merged.

**Resolution:** the two versions were combined into "In development and testing" and the markers were removed. The sentence about `tasks.json`, which only the second branch had added, was kept. Then `git add` and `git commit` completed the merge.

![README.md after resolving the conflict](screenshots/conflict-after.png)

## Test runs

The [first run](https://github.com/muhammadabdullah-tariq/python_git_task/actions/runs/51246709630) failed. `test_ids_stay_unique_after_deleting` found a bug: ids were based on the number of tasks, so after deleting a task, a new one could get an id that was already in use.

![Failed run](screenshots/actions-failed.jpg)

New ids are now one higher than the highest existing id. The [next run](https://github.com/muhammadabdullah-tariq/python_git_task/actions/runs/51246853625) passed.

![Successful run](screenshots/actions-passed.jpg)
