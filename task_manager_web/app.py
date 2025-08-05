import os
from flask import Flask, render_template, request, redirect, url_for

"""
A simple web interface for the command‑line task manager
provided by the user.  This Flask application preserves
the original functionality – tasks can be added, viewed,
marked as complete and deleted – but presents it in a
browser instead of the command line.

Tasks are stored in a plain text file (``Task.txt``) in
the same directory as this script.  Each line of the file
contains a task identifier, the task title and its status
separated by the ``|`` character.  For example::

    1|Buy groceries|incomplete
    2|Call mom|complete

For small personal use this is fine, but for a public web
application you should use a proper database backend and
implement input sanitisation (see the accompanying report
for more details).
"""

# Construct the path to the task file relative to this module
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "Task.txt")

app = Flask(__name__)


def load_tasks():
    """Read tasks from FILE_NAME and return a dictionary.

    The dictionary keys are integer task IDs and the values
    are dictionaries with ``title`` and ``status`` keys.
    """
    tasks = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf‑8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) != 3:
                    # Skip malformed lines
                    continue
                task_id_str, title, status = parts
                try:
                    task_id = int(task_id_str)
                except ValueError:
                    # Skip invalid IDs
                    continue
                tasks[task_id] = {"title": title, "status": status}
    return tasks


def save_tasks(tasks):
    """Persist tasks to FILE_NAME.

    Each task is written on a separate line in the format
    ``id|title|status``.  The file is truncated before
    writing to ensure old tasks are removed.
    """
    with open(FILE_NAME, "w", encoding="utf‑8") as file:
        for task_id, task in tasks.items():
            line = f"{task_id}|{task['title']}|{task['status']}\n"
            file.write(line)


@app.route("/", methods=["GET", "POST"])
def index():
    """Display the task list and handle new task submissions."""
    tasks = load_tasks()
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            # Determine next ID
            task_id = max(tasks.keys(), default=0) + 1
            tasks[task_id] = {"title": title, "status": "incomplete"}
            save_tasks(tasks)
        return redirect(url_for("index"))
    return render_template("index.html", tasks=tasks)


@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    """Mark a task as complete and redirect to the index."""
    tasks = load_tasks()
    if task_id in tasks:
        tasks[task_id]["status"] = "complete"
        save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    """Delete a task and redirect to the index."""
    tasks = load_tasks()
    if task_id in tasks:
        tasks.pop(task_id)
        save_tasks(tasks)
    return redirect(url_for("index"))


if __name__ == "__main__":
    # Run the application in debug mode for development.
    # In production, use a WSGI server such as Gunicorn or uWSGI.
    app.run(debug=True)