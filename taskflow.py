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
def update_task(tasks, old_title, new_title):
    if old_title not in tasks:
        return False

    tasks[tasks.index(old_title)] = new_title.strip()
    return True