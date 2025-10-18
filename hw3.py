tasks = []

def add_task(task):
    tasks.append({"task": task, "done": False})

def view_tasks():
    if not tasks:
        print("No tasks yet.")
    for i, t in enumerate(tasks, 1):
        status = "✅" if t["done"] else "❌"
        print(f"{i}. {t['task']} [{status}]")

def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

def mark_done(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True

# Main loop
while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark Task as Completed")
    print("5. Exit")
    choice = input("Choose an option: ")

    if choice == '1':
        task = input("Enter task: ")
        add_task(task)
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        view_tasks()
        idx = int(input("Enter task number to delete: ")) - 1
        delete_task(idx)
    elif choice == '4':
        view_tasks()
        idx = int(input("Enter task number to mark as done: ")) - 1
        mark_done(idx)
    elif choice == '5':
        break
    else:
        print("Invalid choice.")