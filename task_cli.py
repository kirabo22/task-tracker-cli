import sys
import json
import os
from datetime import datetime


# ----------------------------------------------------------------
# FILE HELPERS
# ----------------------------------------------------------------

def load_tasks():
    """Read tasks.json and return the list of tasks."""
    if not os.path.exists("tasks.json"):
        return []
    with open("tasks.json", "r") as file:
        tasks = json.load(file)
    return tasks


def save_tasks(tasks):
    """Save the list of tasks back to tasks.json."""
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=2)


# ----------------------------------------------------------------
# TASK ACTIONS
# ----------------------------------------------------------------

def add_task(description):
    """Add a brand new task to the list."""
    tasks = load_tasks()

    if tasks:
        next_id = tasks[-1]["id"] + 1
    else:
        next_id = 1

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    new_task = {
        "id": next_id,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task added successfully (ID: {next_id})")


def update_task(task_id, new_description):
    """Find a task by ID and change its description."""
    tasks = load_tasks()

    # Loop through tasks looking for the one with the matching ID
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_description
            task["updatedAt"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_tasks(tasks)
            print(f"Task {task_id} updated successfully.")
            return  # Job done, stop the function here

    # If we get here, no task was found with that ID
    print(f"No task found with ID: {task_id}")


def delete_task(task_id):
    """Remove a task from the list permanently."""
    tasks = load_tasks()

    # Build a new list containing every task EXCEPT the one we want to delete
    updated_tasks = [task for task in tasks if task["id"] != task_id]

    # If the lengths are the same, nothing was removed — ID didn't exist
    if len(updated_tasks) == len(tasks):
        print(f"No task found with ID: {task_id}")
        return

    save_tasks(updated_tasks)
    print(f"Task {task_id} deleted successfully.")


def change_status(task_id, new_status):
    """Find a task by ID and update its status."""
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = new_status
            task["updatedAt"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_tasks(tasks)
            print(f"Task {task_id} marked as '{new_status}'.")
            return

    print(f"No task found with ID: {task_id}")


def list_tasks(filter_status=None):
    """List all tasks, or only tasks matching a specific status."""
    tasks = load_tasks()

    if filter_status:
        tasks = [task for task in tasks if task["status"] == filter_status]

    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Your Tasks ---")
    for task in tasks:
        print(f"  [{task['id']}] {task['description']}")
        print(f"       Status: {task['status']}")
        print(f"       Created:  {task['createdAt']}")
        print(f"       Updated:  {task['updatedAt']}")
        print()


# ----------------------------------------------------------------
# MAIN — the traffic controller
# ----------------------------------------------------------------

def main():
    if len(sys.argv) < 2:
        print("\nUsage: python task_cli.py <command>")
        print("\nAvailable commands:")
        print("  add \"description\"        → Add a new task")
        print("  update <id> \"description\" → Update a task's description")
        print("  delete <id>               → Delete a task")
        print("  mark-in-progress <id>     → Mark a task as in progress")
        print("  mark-done <id>            → Mark a task as done")
        print("  list                      → List all tasks")
        print("  list todo                 → List only todo tasks")
        print("  list in-progress          → List only in-progress tasks")
        print("  list done                 → List only done tasks\n")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Please provide a description. Example: python task_cli.py add \"Buy groceries\"")
            return
        description = sys.argv[2]
        add_task(description)

    elif command == "update":
        if len(sys.argv) < 4:
            print("Please provide an ID and new description. Example: python task_cli.py update 1 \"New description\"")
            return
        task_id = int(sys.argv[2])   # Convert from text to a real number
        new_description = sys.argv[3]
        update_task(task_id, new_description)

    elif command == "delete":
        if len(sys.argv) < 3:
            print("Please provide a task ID. Example: python task_cli.py delete 1")
            return
        task_id = int(sys.argv[2])
        delete_task(task_id)

    elif command == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Please provide a task ID. Example: python task_cli.py mark-in-progress 1")
            return
        task_id = int(sys.argv[2])
        change_status(task_id, "in-progress")

    elif command == "mark-done":
        if len(sys.argv) < 3:
            print("Please provide a task ID. Example: python task_cli.py mark-done 1")
            return
        task_id = int(sys.argv[2])
        change_status(task_id, "done")

    elif command == "list":
        if len(sys.argv) == 3:
            list_tasks(filter_status=sys.argv[2])
        else:
            list_tasks()

    else:
        print(f"Unknown command: '{command}'. Run python task_cli.py to see available commands.")


if __name__ == "__main__":
    main()