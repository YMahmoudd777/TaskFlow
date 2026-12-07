MESSAGE = "Manage your tasks with TaskFlow"
def add_task(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty")

    tasks.append(title.strip())
    return tasks


def count_tasks(tasks):
    return len(tasks)


def remove_task(tasks, title):
    if title not in tasks:
        return False

    tasks.remove(title)
    return True


def get_tasks(tasks):
    return tasks
def search_task(tasks, keyword):
    results = []

    for task in tasks:
        if keyword.lower() in task.lower():
            results.append(task)

    return results