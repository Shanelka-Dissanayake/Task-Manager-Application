# Author: Shanelka
# Date: 1st of March 2025 

#importing the necessary libraries
import json
from datetime import datetime
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

#Define the Task class to represent each task
class Task:
    def __init__ (self, name, description, priority, due_date):
        self.name = name
        self.description = description
        self.priority = priority
        self.due_date = due_date

    def to_dict(self):
        return {
            'name': self.name,
            'description': self.description,
            'priority': self.priority,
            'due_date': self.due_date
        }
#Define the TaskManager class to handle task operations
class TaskManager:
    def __init__ (self, json_file='tasks.json'):
        # Initialize the task manager with an empty task list and a JSON file
        self.tasks = []
        self.json_file = json_file
        self.load_tasks_from_json()

    def load_tasks_from_json(self):
        try:
            with open(self.json_file,'r') as file:
                task_data = json.load(file)
                self.tasks = []
                for data in task_data:
                    # Create Task objects from the loaded data and append to the tasks list
                    task = Task(
                        data['name'],
                        data['description'],
                        data['priority'],
                        data['due_date']
                    )
                    self.tasks.append(task)
                    
        except FileNotFoundError :
            self.tasks = []

    def save_tasks_to_json(self):
        with open(self.json_file, 'w') as file:
             json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    def add_task(self, task):
        self.tasks.append(task)
        self.save_tasks_to_json()

    def delete_task(self, task):
        self.tasks.remove(task)
        self.save_tasks_to_json()

    def update_task(self, old_task, new_task):
        index = self.tasks.index(old_task)
        self.tasks[index] = new_task
        self.save_tasks_to_json()

    def get_filtered_tasks(self, name_filter=None, priority_filter=None, due_date_filter=None):
        filtered = self.tasks # Start with the original list of tasks
        if name_filter: #Apply name filter if provided
            new_filtered = []
            for task in filtered:
                if name_filter.lower() in task.name.lower():
                    new_filtered.append(task)
            filtered = new_filtered
            
        if priority_filter and priority_filter!='All': #Apply priority filter if provided and it's not set to 'All'
            new_filtered = []
            for task in filtered:
                if priority_filter == task.priority:
                    new_filtered.append(task)
            filtered = new_filtered
            
        if due_date_filter: # Apply due date filter if provided
            new_filtered = []
            for task in filtered:
                if due_date_filter == task.due_date:
                    new_filtered.append(task)
            filtered = new_filtered
            
        return filtered
    
    def sort_tasks(self, sort_key, reverse=False):
        if sort_key == 'due_date':
            self.tasks.sort(key=lambda task: datetime.strptime(task.due_date, "%d-%m-%Y"), reverse=reverse)
        else:
            self.tasks.sort(key=lambda task: getattr(task, sort_key), reverse=reverse)


#Creating the GUI using Tkinter

class TaskManagerGUI:
    def __init__(self,root):
        self.root = root
        self.root.title("Personal Task Manager")
        self.task_manager = TaskManager()
        self.sort_order = {'name':False, 'priority':False, 'due_date':False}
        self.setup_gui()
        self.populate_tree()

    def setup_gui(self):
        #Filter section
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(pady=10)

        #Name filter
        tk.Label(filter_frame, text='Name:').grid(row=0,column=0) #Label for name entry box
        self.name_box = tk.Entry(filter_frame) #Creating an entry box for name
        self.name_box.grid(row=0, column=1)

        #Priority filter
        tk.Label(filter_frame, text="Priority:").grid(row=0,column=2) #Label for the priority dropdown box
        self.priority_var = tk.StringVar(value="All") #Holding 'All' always
        self.priority_dropdown = ttk.Combobox(filter_frame, textvariable = self.priority_var, values=["All","High", "Medium", "Low"], state='readonly') #Creating dropdown box for priority filter and make the values readonly
        self.priority_dropdown.grid(row=0,column=3)

        #Due Date filter
        tk.Label(filter_frame, text="Due Date (dd-mm-yyyy):").grid(row=0,column=4) #Label for due date entry box
        self.due_date_box = tk.Entry(filter_frame)#Creating an entry box for the due date
        self.due_date_box.grid(row=0,column=5)
        
        tk.Button(filter_frame, text="Filter", command=self.apply_filter).grid(row=0,column=6, padx=10) #Creating the filter button

        #Task Display Table
        columns = ("name","description","priority","due_date")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings") #Displaying tasks in a table with corresponding column names
        for col in columns:
            self.tree.heading(col, text=col.capitalize(), command=lambda c=col:self.sort_tasks(c)) #Assigning col to c to capture the current value of col
        self.tree.column(columns[0],width=200)
        self.tree.column(columns[1],width=250)
        self.tree.column(columns[2],width=10, anchor='center')
        self.tree.column(columns[3],width=20, anchor='center')

        self.tree.pack(pady=10, fill='both', expand=True)

        #Add, Update and Delete Task
        button_frame=tk.Frame(self.root)
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="Add Task", command=self.add_task_popup).pack(side='left',padx=5)
        tk.Button(button_frame, text="Update Task", command=self.update_task_popup).pack(side='left',padx=5)
        tk.Button(button_frame, text="Delete Task", command=self.delete_task).pack(side='left', padx=5)

    def populate_tree(self, tasks=None):
        #Deleting all the current existing data from the treeview to avoid duplications when filtering
        for item in self.tree.get_children():
            self.tree.delete(item)
        #Rdisplaying the tasks list
        tasks = tasks or self.task_manager.tasks

        for task in tasks:
            self.tree.insert('','end', values=(task.name,task.description,task.priority,task.due_date))

    def apply_filter(self):
        name = self.name_box.get() #retrieving the value in the name entry box
        priority = self.priority_var.get() #retrieving the value in the priority dropdown
        due_date = self.due_date_box.get() #Retrieving the due date in the due date entry box
        filtered_tasks = self.task_manager.get_filtered_tasks(name, priority, due_date) #Getting to display filtered tasks by calling the function and passing the arguments
        self.populate_tree(filtered_tasks) #Populating the tree with the filtered tasks

    def sort_tasks(self, sort_key):
        self.sort_order[sort_key] = not self.sort_order[sort_key]
        self.task_manager.sort_tasks(sort_key, self.sort_order[sort_key]) #Calling sort_tasks from TaskManager class to sort according to the sort key - name, priority, due_date
        self.populate_tree()

    def add_task_popup(self):
        self.task_form("Add Task")

    def delete_task(self):
        item = self.tree.selection() #Assigning the currently selected task

        if item: #Checking if a task is selected 
            values = self.tree.item(item,'values')
            task_to_delete = next((task for task in self.task_manager.tasks if (task.name, task.description, task.priority, task.due_date)== values),None)
            if task_to_delete:
                self.task_manager.delete_task(task_to_delete)
                self.populate_tree()
        else:
            messagebox.showwarning("No task selected!", "Select the task you want to delete")

    def update_task_popup(self):
        item = self.tree.selection() #Assigning the currently selected task

        if item: #Checking if a task is selected
            values = self.tree.item(item, 'values')
            old_task = next((task for task in self.task_manager.tasks if (task.name, task.description, task.priority, task.due_date)== values),None)
            if old_task:
                self.task_form("Update task", old_task)
        else:
            messagebox.showwarning("No task selected!", "Select the task you want to update")

    def task_form(self, title, task=None):
        self.form = tk.Toplevel(self.root) #creates a new top-level window for the task form
        self.form.title(title)

        tk.Label(self.form, text="Name:").grid(row=0, column=0) 
        name_box = tk.Entry(self.form) #label and entry box for task name
        name_box.grid(row=0, column=1)

        tk.Label(self.form, text="Description:").grid(row=1, column=0)
        desc_box = tk.Entry(self.form)#Label and entry box for task description
        desc_box.grid(row=1, column=1)

        tk.Label(self.form, text="Priority:").grid(row=2, column=0)
        #Label and dropdown menu for priority 
        priority_var = tk.StringVar(value="High")
        priority_dropdown = ttk.Combobox(self.form, textvariable=priority_var, values=["High", "Medium", "Low"], state="readonly")
        priority_dropdown.grid(row=2, column=1)

        tk.Label(self.form, text="Due Date (dd-mm-yyyy):").grid(row=3, column=0)
        due_date_box = tk.Entry(self.form)#Label and entry box for task due date
        due_date_box.grid(row=3, column=1)

        if task: #Check if a task is passed amd fill the widgets with details
            name_box.insert(0, task.name)
            desc_box.insert(0, task.description)
            priority_var.set(task.priority)
            due_date_box.insert(0, task.due_date)

        #Function to save a created or updated task
        def save_task():
            #retrieving what's on the entry boxes 
            name = name_box.get()
            desc = desc_box.get()
            priority = priority_var.get()
            due_date = due_date_box.get()

            if not name or not desc or not due_date:
                messagebox.showerror("Error","Fields can not be empty") #Displaying a error message if required fields are not filled
                return
            
            try: #Validationg due date format 
                datetime.strptime(due_date, "%d-%m-%Y")
            except ValueError:
                messagebox.showerror("Error", "Invalid date format! Use dd-mm-yyyy.")
                return

            new_task = Task(name, desc, priority, due_date)

            if task:
                self.task_manager.update_task(task, new_task) #If a task is passed, updating it
            else:
                self.task_manager.add_task(new_task) 

            self.populate_tree() #repopulate the treeview of tasks list
            self.form.destroy() #close the form after saving the form


        tk.Button(self.form, text="Save", command=save_task).grid(row=4, column=0, columnspan=2, pady=5)

# Main program execution
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerGUI(root)
    root.mainloop()     
