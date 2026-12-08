from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []


# Add a validated task
def add_task(title, description, due_date):
    # Stop if any input is bad
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(f"Error: {error}")
        return
    # Build task dict
    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Mark task done (0-based index)
def mark_task_as_complete(index, tasks=tasks):
    # Check index type and range
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Error: Invalid task number.")
        return
    # Skip if already done
    if tasks[index]["completed"]:
        print("Task is already complete.")
        return
    tasks[index]["completed"] = True
    print("Task marked as complete!")


# Show pending tasks
def view_pending_tasks(tasks=tasks):
    found = False
    for i, task in enumerate(tasks):
        if not task["completed"]:
            found = True
            # Show 1-based number
            print(f"{i + 1}. {task['title']} - {task['description']} "
                  f"(Due: {task['due_date']})")
    if not found:
        print("No pending tasks.")


# Percent of tasks done
def calculate_progress(tasks=tasks):
    if not tasks:
        return 0
    done = sum(1 for task in tasks if task["completed"])
    progress = (done / len(tasks)) * 100
    return progress