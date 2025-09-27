#Author : Shanelka
#Date : 1st of March 2025

#Defining a list for storing tasks
tasks = []
task=[]

#Initializing variables
answer =""
task_name= ""
description=""
priority=""
due_date=""

# File to store tasks
task_file = "tasks.txt"

#definig functions

# Load tasks from file on startup
def load_tasks_from_file():
    global tasks
    try:
        with open(task_file, "r") as file:
            for line in file:
                tasks.append(line.strip().split(" | "))
    except FileNotFoundError:
        print("\nNo previous tasks found. Starting fresh.")

# File handling functions for saving and loading tasks
def save_tasks_to_file():
    with open(task_file, "w") as file:
        for task in tasks:
            file.write(" | ".join(task) + "\n")

#Function for creating a new task
def create_task():
    task_name = input("\nEnter the task name: ")
    description = input("Enter the description: ")
    priority = input("Enter the priority: ")
    due_date = input("Enter the due date: ")
    #Include user inputs in another list called task
    task = [task_name, description, priority, due_date]
    tasks.append(task) #Appending task to the big tasks list
    save_tasks_to_file()
    print(f"\nNew task \'{task_name}\' is successfully added!")

#Function for view a task
def view_task():
    while True:
        try:
            task_num = int(input("\nWhich task do you want to view? \n(Enter '0' to exit and restart): "))
            if task_num==0:
                break
            if tasks==[]: #If there's no tasks but user still wants to view
                print("\nNo tasks to view") 
                break
            elif (task_num-1)<0 or (task_num-1)>=len(tasks): #Validate the user entered number is a task number 
                print("\nPlease enter a valid task number!")
                continue
        except (IndexError, ValueError):
            print("\nInvalid input! Enter a number!")
            continue
        else:
            print("\n",tasks[task_num-1])
            break

#Function for updating a task
def update_task():
    while True:
        try:
            task_num = int(input("\nWhich task do you want to update? \n(Enter '0' to exit and restart): "))
            if task_num == 0:
                break
            if tasks==[]: #If there's no tasks but user still wants to update
                print("\nNo tasks to update")
                break
            elif (task_num-1)<0 or (task_num-1)>=len(tasks): #Validate the user entered number is a task number
                print("\nPlease enter an existing valid task number!")
                continue
        except (ValueError,IndexError):
            print("\nInvalid input! Enter a number!")
        else:
            task_name = str(input("Enter the updated task name: "))
            description = str(input("Enter the updated description: "))
            priority = str(input("Enter the updated priority: "))
            due_date = str(input("Enter the updated due date: "))
            task = [task_name, description, priority, due_date]
            #Replace the old task with the updated task
            tasks[task_num-1] = task
            save_tasks_to_file()
            print(f"\nSuccessfully updated the task number {task_num}!")

#Function for deleting a task
def delete_task():
    while True:
        try:
            task_num = int(input("\nWhich task do you want to delete? \n(Enter '0' to exit and restart): "))
            if task_num == 0:
                break
            if tasks==[]: #If there's no tasks but user still wants to delete
                print("\nNo tasks to delete")
                break
            elif (task_num-1)<0 or (task_num-1)>=len(tasks): #Validate the user entered number is a task number
                print("\nPlease enter an existing valid task number!")
                continue
        except (ValueError,IndexError):
            print("\nInvalid input! Enter a number!")
        else:
            tasks.pop(task_num-1)
            save_tasks_to_file()
            print(f"\nSuccesfully deleted task number {task_num}!")

#Main program 
#Asking user what they want
if __name__ == "__main__":
    load_tasks_from_file()
    while True:
        while True:
            try: #Input validation
                answer = input("""
Your Personal Task Manager!

To add a task, type "Add",
To view a task, type "View",
To update a task, type "Update",
To delete a task, type "Delete"'
To exit, type "Exit"

Enter What you want to do: """)
                break
            except (IndexError, ValueError):
                print("Invalid Input! Type the correct form!")
                continue
        if answer.lower()=="add":
            create_task() #Call the function to create a new task
            continue
        elif answer.lower()=="view":
            view_task() #Call the function to view a task
            continue
        elif answer.lower()=="update":
            update_task() #Call the function to update a existing task
            continue   
        elif answer.lower()=="delete":
            delete_task() #Call the function to delete a existing task
            continue
        elif answer.lower()=="exit":
            print("You exited the Task Manager") #Exit the program
            break
        else:
            print("Invalid Input!")
            continue
