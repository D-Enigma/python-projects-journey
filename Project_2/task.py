TASKS_FILE = "tasks.txt"

def load_tasks():
    try:
        with open(TASKS_FILE, "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def add_task():
    task = input("Enter task: ").strip()
    if task:
        tasks = load_tasks()
        tasks.append(f"[ ] {task}")
        save_tasks(tasks)
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
    else:
        print("\n--- Your Tasks ---")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def mark_done():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to mark.")
        return
    view_tasks()
    try:
        choice = int(input("Enter task number to mark done: "))
        if 1 <= choice <= len(tasks):
            tasks[choice - 1] = tasks[choice - 1].replace("[ ]", "[✔]")
            save_tasks(tasks)
            print("Task marked as done!")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Enter a valid number.")

def delete_task():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to delete.")
        return
    view_tasks()
    try:
        choice = int(input("Enter task number to delete: "))
        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            save_tasks(tasks)
            print(f"Deleted: {removed}")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Enter a valid number.")

def main():
    while True:
        print("\n--- To-Do List App ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose option: ")
        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            mark_done()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()
# Clone the repo (replace with your username)

