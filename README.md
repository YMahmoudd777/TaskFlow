 TaskFlow Project

 1. Project Description
TaskFlow is a simple task management system developed using Python.

The project allows users to:
- Add new tasks.
- Count the number of tasks.
- Remove existing tasks.
- Retrieve tasks.
- Search for tasks.

 2. Testing Framework
We used **PyTest** to test the TaskFlow functions and verify that they work correctly.

To run all tests, use:

```bash
python -m pytest -v
```

 3. Test Cases

We created 13 test cases covering normal situations, edge cases, and exception handling.

 A. Normal Test Cases
These tests check whether the functions work correctly with valid inputs.

1. `test_count_tasks`: Checks counting multiple tasks.
2. `test_add_task`: Checks adding a valid task.
3. `test_remove_task`: Checks removing an existing task.

 B. Edge Test Cases
These tests check unusual or boundary inputs.

1. `test_count_tasks_empty_list`: Checks counting an empty list.
2. `test_count_tasks_one_item`: Checks counting a list containing one task.
3. `test_remove_nonexistent_task`: Checks removing a task that does not exist.
4. `test_add_task_trims_outer_spaces`: Checks whether extra spaces are removed from the beginning and end of a task title.

 C. Exception Test Cases
These tests verify that the program raises the correct exception when invalid input is provided.

1. `test_add_task_empty_title`: Checks that an empty task title raises a ValueError.
2. `test_add_task_spaces_only`: Checks that a title containing only spaces raises a ValueError.

 4. Parametrized Testing

We used `pytest.mark.parametrize` to test the `count_tasks` function with four different inputs.

| Input | Expected Result | Reason |
|---|---:|---|
| Empty list `[]` | 0 | Tests the empty-list boundary case. |
| One task | 1 | Tests counting a single task. |
| Three tasks | 3 | Tests counting multiple tasks. |
| Two tasks | 2 | Tests another list size to verify correct counting. |

Parametrization allows us to test multiple inputs using one test function.

 5. Fixtures

We created a PyTest fixture named `sample_tasks`.

It provides a reusable list of sample tasks for tests that need initial data.

This avoids repeating the same setup code and helps keep tests organized.

 6. Why These Test Cases Were Selected

We selected different test cases to check the behavior of the system under different conditions:

- Normal cases verify that the main functions work with valid data.
- Edge cases check boundary situations and unusual inputs.
- Exception cases verify that invalid task titles are handled correctly.
- Parametrized cases verify that counting works with different list sizes.

 7. Important Behaviors Not Yet Tested

Although the current tests pass, some behaviors still need additional testing:

1. Removing a task when multiple tasks have the same title.
2. Passing non-string values as task titles.
3. Testing the `search_task` function with different keywords.
4. Testing the `get_tasks` function.

These behaviors were not included in the current test suite and may need additional tests in the future.

 8. Test Results

The complete test suite was executed successfully.

Final Result: 13 passed

All 13 test cases passed without failures.