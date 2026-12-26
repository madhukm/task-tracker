# Task Tracker

A simple task management web app built with Flask. Add, view, and remove tasks with priority levels — all persisted to a local JSON file.

## Project Structure

```
code/
├── app.py                  # Flask backend (API routes)
├── task_tracker.py         # Original CLI version
├── tasks.json              # Auto-generated task storage file
├── requirements.txt        # Python dependencies
└── templates/
    └── index.html          # Frontend UI
```

## Features

- Add tasks with a name and priority (1 = highest, 5 = lowest)
- Tasks are automatically sorted by priority in ascending order
- Remove tasks directly from the UI
- Tasks persist to `tasks.json` between sessions
- Input validation on both frontend and backend

## Requirements

- Python 3.8+
- Flask 3.0+

## Setup & Running

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Start the Flask server:
   ```bash
   python app.py
   ```

3. Open your browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

## API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/tasks` | Returns all tasks as a JSON array |
| `POST` | `/tasks` | Adds a new task |
| `DELETE` | `/tasks/<index>` | Removes task at the given index |

### POST /tasks — Request Body

```json
{
  "name": "Buy groceries",
  "priority": 2
}
```

### Validation Rules

- `name` — must be a non-empty string
- `priority` — must be an integer between 1 and 5 (inclusive)

## Data Storage

Tasks are saved to `tasks.json` in the project root. The file is created automatically when the first task is added. Example format:

```json
[
  { "name": "Buy groceries", "priority": 1 },
  { "name": "Read a book", "priority": 3 }
]
```

## CLI Version

The original command-line version is available in `task_tracker.py` and can be run independently:

```bash
python task_tracker.py
```
