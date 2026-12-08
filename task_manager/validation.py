from datetime import datetime


# Title: not empty, max 100
def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Title must be text.")
    if len(title.strip()) == 0:
        raise ValueError("Title cannot be empty.")
    if len(title) > 100:
        raise ValueError("Title cannot exceed 100 characters.")
    return True


# Description: not empty, max 500
def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Description must be text.")
    if len(description.strip()) == 0:
        raise ValueError("Description cannot be empty.")
    if len(description) > 500:
        raise ValueError("Description cannot exceed 500 characters.")
    return True


# Due date: real date, YYYY-MM-DD
def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Due date must be text in YYYY-MM-DD format.")
    if len(due_date.strip()) != 10:
        raise ValueError("Due date must be in YYYY-MM-DD format.")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date. Use a real date in YYYY-MM-DD format.")
    return True