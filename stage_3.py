# Author: Shanelka
# Date: 1st of March 2025 (updated for JSON + dictionaries + datetime validation)

#importing the necessary libraries
import json
import time
from datetime import datetime


# File to store tasks
task_file = "tasks.json"

# List to store tasks (as dictionaries)
tasks = []

# Load tasks from JSON file on startup
def load_tasks_from_file():
    global tasks
    try:
        with open(task_file, "r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        print("\nNo previous tasks found. Starting Fresh!")
        tasks = []
        
# Save tasks to JSON file
def save_tasks_to_file():
    with open(task_file, "w") as file:
        json.dump(tasks, file, indent=4)

#Create a new task
def create_task():
    global tasks
    task_name = input("\nEnter the task name: ")
    description = input("Enter the description: ")

    while True:
        priority = input("Enter the priority (High, Medium, Low): ")
        if priority.lower() in ['high','medium','low']:
            break
        else:
            print("\nPlease enter a valid priority (High, Medium, Low): ")

    while True:
        due_date = input("Enter the due date (dd-mm-yyyy): ")
        try:
            datetime.strptime(due_date,"%d-%m-%Y")
            break
        except ValueError:
            print("\nInvalid date format! Please enter the date in the format dd-mm-yyy")

    task = {
        "name": task_name,
        "description": description,
        "priority": priority,
        "due_date": due_date
        }
    tasks.append(task)
    save_tasks_to_file()
    print(f"\nNew task '{task_name}' successfully added!")

#View a task
def view_task():
    if not tasks:
        print("\nNo tasks to view.")
        return
    print("\nCurrent tasks:")
    for index, task in enumerate (tasks, start=1):
        print(f"{index}. {task['name']}")

    while True:
        try:
            task_num = int(input("\nEnter task number to view the task details (0 to cancel): "))
            if task_num == 0:
                return
            if 1 <= task_num <= len(tasks):
                task = tasks[task_num -1]
                print ("\nTask details,")
                time.sleep(1)
                for key, value in task.items():
                    print(f"\n{key.capitalize()}: {value}")
                print()
            else:
                print("\nInvalid task number!")
        except (ValueError, IndexError):
            print("\nPlease enter a valid task number.")

#Update a task
def update_task():
    global tasks
    if not tasks:
        print("\nNo tasks to update.")
        return

    print("\nCurrent tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['name']}")

    while True:
        try:
            task_num = int(input("\nEnter task number to update the task (0 to cancel): "))
            if task_num == 0:
                return
            if 1 <= task_num <= len(tasks):
                task = tasks[task_num - 1]
                
                up_name = input(f"Updated Name (Current: {task['name']}): ")
                if up_name:
                    task['name'] = up_name

                up_description = input(f"Updated Description (Current: {task['description']}): ")
                if up_description:
                    task['description'] = up_description

                while True:
                    up_priority = input(f"Updated Priority (Current: {task['priority']}): ")
                    if not up_priority:
                        break
                    if up_priority.lower() in ["high", "medium", "low"]:
                        task['priority'] = up_priority
                        break
                    else:
                        print("\nPlease enter a valid priority (High, Medium, Low)")

                up_due_date = input(f"Updated Due Date (Current: {task['due_date']}): ")
                if up_due_date:
                    try:
                        datetime.strptime(up_due_date, "%d-%m-%Y")
                        task['due_date'] = up_due_date
                    except ValueError:
                        print("\nInvalid date format. Please enter the date in the format dd-mm-yyyy")
                        continue

                save_tasks_to_file()
                print(f"\nTask number {task_num} successfully updated!")
                return
            else:
                print("\nInvalid task number.")
        except (ValueError, IndexError):
            print("\nPlease enter a valid task number.")

# Delete a task
def delete_task():
    global tasks
    if not tasks:
        print("\nNo tasks to delete.")
        return

    print("\nCurrent tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['name']}")

    while True:
        try:
            task_num = int(input("\nEnter task number to delete the task (0 to cancel): "))
            if task_num == 0:
                return
            if 1 <= task_num <= len(tasks):
                removed_task = tasks.pop(task_num - 1)
                save_tasks_to_file()
                print(f"\nSuccessfully deleted task: {removed_task['name']}")
                return
            else:
                print("\nInvalid task number.")
        except (ValueError, IndexError):
            print("\nPlease enter a valid task number.")

# Main program loop
if __name__ == "__main__":
    load_tasks_from_file()
    while True:
        answer = input("""\n\nWelcome to Task Manager!


To add a task, type 'Add'
To view a task, type 'View'
To update a task, type 'Update'
To delete a task, type 'Delete'
To exit, type 'Exit'

What do you want to do?: """).lower()

        if answer == "add":
            create_task()
        elif answer == "view":
            view_task()
        elif answer == "update":
            update_task()
        elif answer == "delete":
            delete_task()
        elif answer == "exit":
            save_tasks_to_file()
            print("\nExiting...")
            time.sleep(2)
            print("\nYou have exited the Task Manager! Goodbye!")
            break
        else:
            print("\nInvalid input!\n")
