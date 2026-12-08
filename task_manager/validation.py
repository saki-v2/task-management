from datetime import datetime


# Title: not empty
def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        print("Error: Title cannot be empty.")
        return False
    return True


# Description: not empty
def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        print("Error: Description cannot be empty.")
        return False
    return True


# Due date: real date, YYYY-MM-DD
def validate_due_date(due_date):
    if not isinstance(due_date, str) or len(due_date.strip()) != 10:
        print("Error: Due date must be in YYYY-MM-DD format.")
        return False
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError:
        print("Error: Invalid date. Use a real date in YYYY-MM-DD format.")
        return False
    return True
