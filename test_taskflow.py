import pytest
from taskflow import count_tasks, add_task, remove_task, get_tasks, search_task, set_task_priority, get_task_priority


@pytest.fixture
def sample_tasks():
    return ["Study Python", "Practice Git", "Review"]


def test_count_tasks(sample_tasks):
    """Requirement: Count the total number of tasks."""
    result = count_tasks(sample_tasks)

    assert result == 3


def test_add_task():
    """Requirement: Add a new task to the task list."""
    tasks = []

    result = add_task(tasks, "Learn Python")

    assert result == ["Learn Python"]


def test_add_task_empty_title():
    """Requirement: Reject an empty task title."""
    tasks = []

    with pytest.raises(ValueError, match="cannot be empty"):
        add_task(tasks, "")


def test_add_task_spaces_only():
    """Requirement: Reject a task title containing only spaces."""
    tasks = []

    with pytest.raises(ValueError, match="cannot be empty"):
        add_task(tasks, "   ")


def test_remove_task(sample_tasks):
    """Requirement: Remove an existing task successfully."""
    result = remove_task(sample_tasks, "Study Python")

    assert result is True
    assert sample_tasks == ["Practice Git", "Review"]


def test_remove_nonexistent_task():
    """Requirement: Return False when the task does not exist."""
    tasks = ["Study Python", "Practice Git"]

    result = remove_task(tasks, "Play Football")

    assert result is False
    assert tasks == ["Study Python", "Practice Git"]


@pytest.mark.parametrize(
    "tasks, expected",
    [
        ([], 0),
        (["Study Python"], 1),
        (["Study", "Git", "Python"], 3),
        (["Study", "Git"], 2),
    ]
)
def test_count_tasks_parametrize(tasks, expected):
    """Requirement: Count tasks correctly with different list sizes."""
    assert count_tasks(tasks) == expected


def test_add_task_trims_outer_spaces():
    """Requirement: Remove leading and trailing spaces from task titles."""
    tasks = []
    add_task(tasks, "    Read   ")

    assert tasks == ["Read"]


def test_get_tasks(sample_tasks):
    """Requirement: Retrieve all tasks from the task list."""
    result = get_tasks(sample_tasks)

    assert result == ["Study Python", "Practice Git", "Review"]


def test_search_task(sample_tasks):
    """Requirement: Find tasks containing the search keyword."""
    result = search_task(sample_tasks, "Python")

    assert result == ["Study Python"]


def test_search_task_case_insensitive(sample_tasks):
    """Requirement: Search for tasks without case sensitivity."""
    result = search_task(sample_tasks, "python")

    assert result == ["Study Python"]


def test_search_task_no_match(sample_tasks):
    """Requirement: Return an empty list when no task matches."""
    result = search_task(sample_tasks, "Football")

    assert result == []

def test_set_task_priority():
    priorities = {}

    result = set_task_priority(priorities, "Study Python", "High")

    assert result == {"Study Python": "High"}


def test_get_task_priority():
    priorities = {"Study Python": "High"}

    result = get_task_priority(priorities, "Study Python")

    assert result == "High"


def test_get_task_priority_default():
    priorities = {}

    result = get_task_priority(priorities, "Study Python")

    assert result == "Medium"

def test_set_task_priority_invalid():
    priorities = {}

    with pytest.raises(ValueError, match="Invalid priority"):
        set_task_priority(priorities, "Study Python", "Urgent")