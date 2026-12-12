 TaskFlow

TaskFlow is a simple Python task management system developed as part of the Software Maintenance and Evolution practical project.

 1. Project Features

The system provides the following functions:

- `add_task(tasks, title)`: Adds a new task and removes unnecessary spaces from the title. It rejects empty titles.
- `count_tasks(tasks)`: Returns the total number of tasks.
- `remove_task(tasks, title)`: Removes an existing task and returns True, or returns False if the task does not exist.
- `get_tasks(tasks)`: Returns the task list.
- `search_task(tasks, keyword)`: Searches for tasks using a case-insensitive keyword.

 2. Project Structure

```text
TaskFlow/
│
├── taskflow.py
├── test_taskflow.py
├── README.md
└── .gitignore
```

3. Testing with PyTest

We used PyTest to verify that the TaskFlow functions work correctly.

The project contains "15 test cases" covering normal behavior, edge cases, and exception handling.

 A. Normal Test Cases

1. `test_count_tasks`: Checks that the number of tasks is counted correctly.
2. `test_add_task`: Checks that a new task is added successfully.
3. `test_remove_task`: Checks that an existing task is removed.
4. `test_get_tasks`: Checks that all tasks are retrieved.
5. `test_search_task`: Checks that tasks can be found using a keyword.
6. `test_search_task_case_insensitive`: Checks case-insensitive searching.

 B. Edge Test Cases

1. `test_remove_nonexistent_task`: Checks removing a task that does not exist.
2. `test_add_task_trims_outer_spaces`: Checks that unnecessary spaces are removed from task titles.
3. `test_search_task_no_match`: Checks that an empty list is returned when no task matches.

 C. Exception Test Cases

1. `test_add_task_empty_title`: Checks that an empty task title raises ValueError.
2. `test_add_task_spaces_only`: Checks that a title containing only spaces raises ValueError.


 4. Parametrized Testing

We used `pytest.mark.parametrize` to test `count_tasks` with four different inputs:

| Input | Expected Result |
|---|---:|
| Empty list `[]` | 0 |
| One task `["Study Python"]` | 1 |
| Three tasks `["Study", "Git", "Python"]` | 3 |
| Two tasks `["Study", "Git"]` | 2 |

This allows us to test multiple input cases using the same test function.

 5. Fixtures

We created a fixture called `sample_tasks` to provide reusable test data.

python
@pytest.fixture
def sample_tasks():
    return ["Study Python", "Practice Git", "Review"]


PyTest provides this data to tests that request the `sample_tasks` argument.

 6. Test Results

To run all tests, use:
python -m pytest -v

Final Result: 15 passed

All 15 test cases passed successfully.

 7. Remaining Untested Behaviors

Some behaviors are not currently covered by tests:

- Removing a task when duplicate titles exist.
- Passing non-string task titles.
- Searching with an empty keyword.
- Passing a non-string search keyword.

These cases may require additional requirements before deciding how the system should handle them.

 8. Conclusion

The TaskFlow project demonstrates basic software maintenance, version control using Git, and automated testing using PyTest.

The tests help verify expected behavior and detect potential problems after code changes.