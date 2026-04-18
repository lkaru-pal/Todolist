
import tkinter as tk 
from tkinter import messagebox 

root = tk.Tk() # This will create the main window
root.title("To-Do List <3") # Set the title of the window 
root.geometry("300x400") # This will set the size of the window 
root.configure(bg="#FF96A1") # Changing the background colour to pink!

tasklist = [] # This will store the tasks 

# Function to add tasks 

def addTask():
    tasklist = tasklist_entry.get() # Gets the task from input field 
 
    if tasklist: 
        
        tasklist.__add__(tasklist) # Adds the task to the list 
        tasklist_box.insert(tk.END, tasklist) # Displays the task in the listbox 
        tasklist_entry.delete(0, tk.END) # Clears the input field 

    else: 
        messagebox.showwarning("Warning", "The task cannot be empty :3 !") # displays message if there is an empty input field


# Functions to remove the task 

def removeTask():
    try:
        select_index = tasklist_box.curselection()[0] # Get index of the selected task
        tasklist_box.delete(select_index) # removes the task from the list box
        del tasklist[select_index]  # removes a task from list 

    except IndexError:
        messagebox.showwarning("Warning", "You didnt select a task :3 !")  # shows a warning if no task is selected 

# Creating the Input, buttons and task list 

# Input field 
tasklist_entry = tk.Entry(root, width=30)
tasklist_entry.pack(pady=10)
tasklist_entry.configure(bg="#FFD0D4")

# Buttons (adding and removing tasks)

add_button = tk.Button(root, text="Input your task!", command=addTask)
add_button.pack()


remove_button = tk.Button(root, text="Remove any task !", command=removeTask)
remove_button.pack()

# To display the tasks 
tasklist_box = tk.Listbox(root, width=40, height=15)
tasklist_box.pack(pady=10)

root.mainloop()


