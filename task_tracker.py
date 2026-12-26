class Task:
    def __init__(self, name, priority):
        self.name = name
        self.priority = priority

    def __str__(self):
        return f"[Priority {self.priority}] {self.name}"

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, name, priority):
        task = Task(name, priority)
        self.tasks.append(task)
        self.tasks.sort(key=lambda x: x.priority)

    def list_tasks(self):
        if not self.tasks:
            print("No tasks found.")
        for i, task in enumerate(self.tasks):
            print(f"{i + 1}. {task}")

    def remove_task(self, index):
        if index < 0 or index >= len(self.tasks):
            raise IndexError("Task index out of range.")
        self.tasks.pop(index)

def print_menu():
    print("\nTask Tracker")
    print("1. Add task")
    print("2. List tasks")
    print("3. Remove task")
    print("4. Exit")

def main():
    manager = TaskManager()
    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter task name: ").strip()
            if not name:
                print("Task name cannot be empty.")
                continue
            priority_input = input("Enter priority (1-5): ")
            if not priority_input.isdigit() or not (1 <= int(priority_input) <= 5):
                print("Priority must be an integer between 1 and 5.")
                continue
            manager.add_task(name, int(priority_input))
            print("Task added.")

        elif choice == "2":
            manager.list_tasks()

        elif choice == "3":
            manager.list_tasks()
            index_input = input("Enter task number to remove: ")
            if not index_input.isdigit():
                print("Please enter a valid integer.")
                continue
            try:
                manager.remove_task(int(index_input) - 1)
                print("Task removed.")
            except IndexError as e:
                print(e)

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()