# CODSOFT Internship - To-Do List Application

tasks = []

def add_task():
    task = input("Enter a new task: ").strip()
    if task:
        tasks.append({"name": task, "completed": False})
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n--- Your To-Do List ---")
    for number, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{number}. {task['name']} - {status}")

def update_task():
    view_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter the task number to update: "))
        if 1 <= number <= len(tasks):
            new_name = input("Enter the new task: ").strip()
            if new_name:
                tasks[number - 1]["name"] = new_name
                print("Task updated successfully!")
            else:
                print("Task cannot be empty.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    view_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter the task number to delete: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print(f"Task '{removed['name']}' deleted successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def mark_completed():
    view_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter the task number to mark as completed: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ").strip()

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        mark_completed()
    elif choice == "6":
        print("Thank you for using the To-Do List Application!")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 6.")
