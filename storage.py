tasks = {}


def get_tasks_from_storage(done=None, q=None):

    result = []

    for task in tasks.values():
        if done is not None and task["done"] != done:
            continue
        if q and q.lower() not in task["title"].lower():
            continue
        result.append(task)
    return result


def create_task_in_storage(task):
    global current_id

    current_id += 1

    tasks[current_id] = {
        "id": current_id,
        "title": task.title,
        "description": task.description,
        "done": False,
    }

    return tasks[current_id]


def get_task_from_storage(task_id):
    return tasks.get(task_id)


def delete_task_in_storage(task_id):
    if task_id not in tasks:
        return None
    return tasks.pop(task_id)


def update_task_in_storage(task_id, task):
    if task_id not in tasks:
        return None
    tasks[task_id] = {
        "id": task_id,
        "title": task.title,
        "description": task.description,
        "done": task.done,
    }
    return tasks[task_id]


def patch_task_in_storage(task_id, task):
    if task_id not in tasks:
        return None
    stored_task = tasks[task_id]

    if task.title is not None:
        stored_task["title"] = task.title
    if task.description is not None:
        stored_task["description"] = task.description
    if task.done is not None:
        stored_task["done"] = task.done

    return stored_task
