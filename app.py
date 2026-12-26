import json
import os
from flask import Flask, jsonify, request, render_template

app = Flask(__name__)
TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(load_tasks())


@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    name = data.get("name", "").strip()
    priority = data.get("priority")

    if not name:
        return jsonify({"error": "Task name cannot be empty."}), 400
    if len(name) < 2 or len(name) > 15:
        return jsonify({"error": "Task name must be between 2 and 15 characters."}), 400
    if name.isdigit():
        return jsonify({"error": "Task name must not contain only digits."}), 400
    if not isinstance(priority, int) or not (1 <= priority <= 5):
        return jsonify({"error": "Priority must be an integer between 1 and 5."}), 400

    tasks = load_tasks()
    tasks.append({"name": name, "priority": priority})
    tasks.sort(key=lambda x: x["priority"])
    save_tasks(tasks)
    return jsonify({"message": "Task added."}), 201


@app.route("/tasks/<int:index>", methods=["DELETE"])
def remove_task(index):
    tasks = load_tasks()
    if index < 0 or index >= len(tasks):
        return jsonify({"error": "Task index out of range."}), 400
    tasks.pop(index)
    save_tasks(tasks)
    return jsonify({"message": "Task removed."})


if __name__ == "__main__":
    app.run(debug=True)
