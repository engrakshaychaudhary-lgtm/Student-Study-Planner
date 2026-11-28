import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"

# Load saved tasks
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        tasks = json.load(file)
else:
    tasks = []

# Upgrade old tasks safely
for task in tasks:
    task.setdefault("done", False)
    task.setdefault("due_date", "No due date")
    task.setdefault("priority", "Medium")


def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def show_tasks(task_list):
    if not task_list:
        print("No tasks found!")
        return

    for i, task in enumerate(task_list, start=1):
        status = "Done" if task["done"] else "Pending"

        print(
            i, ".", task["name"],
            "|", status,
            "| Due:", task.get("due_date", "No due date"),
            "| Priority:", task.get("priority", "Medium")
        )


while True:
    print("\n===== Student Study Planner =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. View Pending Tasks")
    print("7. Exit")

    choice = input("Enter your choice: ")

    # Add Task
    if choice == "1":
        name = input("Enter task name: ").strip()

        if not name:
            print("Task name cannot be empty!")
            continue

        due_date = input("Enter due date (DD-MM-YYYY): ").strip()

        if due_date:
            try:
                datetime.strptime(due_date, "%d-%m-%Y")
            except ValueError:
                print("Invalid date format!")
                continue
        else:
            due_date = "No due date"

        priority = input("Enter priority (High/Medium/Low): ").strip().capitalize()

        if priority not in ["High", "Medium", "Low"]:
            print("Invalid priority!")
            continue

        tasks.append({
            "name": name,
            "done": False,
            "due_date": due_date,
            "priority": priority
        })

        save_tasks()
        print("Task added successfully!")

    # View Tasks
    elif choice == "2":
        print("\nYour Tasks:")
        show_tasks(tasks)

    # Complete Task
    elif choice == "3":
        if not tasks:
            print("No tasks available!")
            continue

        show_tasks(tasks)

        try:
            num = int(input("Enter task number to complete: "))

            if 1 <= num <= len(tasks):
                tasks[num - 1]["done"] = True
                save_tasks()
                print("Task completed successfully!")
            else:
                print("Invalid task number!")

        except ValueError:
            print("Please enter a valid number!")

    # Delete Task
    elif choice == "4":
        if not tasks:
            print("No tasks available!")
            continue

        show_tasks(tasks)

        try:
            num = int(input("Enter task number to delete: "))

            if 1 <= num <= len(tasks):
                deleted_task = tasks.pop(num - 1)
                save_tasks()
                print(deleted_task["name"], "deleted successfully!")
            else:
                print("Invalid task number!")

        except ValueError:
            print("Please enter a valid number!")

    # Search Task
    elif choice == "5":
        search = input("Enter task name to search: ").strip().lower()
        found_tasks = []

        for task in tasks:
            if search in task["name"].lower():
                found_tasks.append(task)

        if found_tasks:
            print("\nSearch Results:")
            show_tasks(found_tasks)
        else:
            print("Task not found!")

    # View Pending Tasks
    elif choice == "6":
        pending_tasks = []

        for task in tasks:
            if not task["done"]:
                pending_tasks.append(task)

        print("\nPending Tasks:")
        show_tasks(pending_tasks)

    # Exit
    elif choice == "7":
        save_tasks()
        print("Your tasks have been saved!")
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1 to 7.")