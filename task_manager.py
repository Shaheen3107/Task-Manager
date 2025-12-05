# Sample list of tasks
tasks = [
    {"title": "Buy groceries", "description": "Milk, Eggs, Bread", "priority": "High", "status": "Pending", "due_date": "2025-12-03"},
    {"title": "Call mom", "description": "Check how she is doing", "priority": "Medium", "status": "Pending", "due_date": "2025-12-02"},
    {"title": "Finish Python project", "description": "Complete Personal Task Manager", "priority": "High", "status": "Pending", "due_date": "2025-12-05"},
    {"title": "Exercise", "description": "Jog for 30 minutes", "priority": "Low", "status": "Pending", "due_date": "2025-12-02"},
    {"title": "Read book", "description": "Read 20 pages of novel", "priority": "Medium", "status": "Pending", "due_date": "2025-12-04"},
    {"title": "Clean room", "description": "Organize desk and closet", "priority": "Low", "status": "Completed", "due_date": "2025-12-01"}
]

# display task
def view_task():
    if not tasks:
        print("invalid task")
        return
    for idx,task in enumerate(tasks,1):
        print(f"{idx}.Title : {task['title']}")
        print(f"    Description : {task['description']}")
        print(f"    Priority : {task['priority']}")
        print(f"    Status : {task['status']}")
        print(f"    Due date : {task['due_date']}")
        print("-" * 30)

def add_task():
    title = input("enter the title : ")
    description = input("enter description : ")
    priority = input("enter priority low/medium/high : ")
    due_date = input("enter due date DD/MM/YYYY : ")
    tasks.append({"title": title, "description": description, "priority": priority, "status": "completed", "due_date": due_date})
    print("Task added successfully!")

def complete_task():
    view_task()
    option = int(input("enter task number to mark complete : "))
    if 1 <= option <= len(tasks):
        tasks[option-1]["status"] = "completed"
        print(f"task '{tasks[option-1]['title']}' mask as completed")
    else:
        print("invalid task number")

def delete_task():
    view_task()
    option = int(input("enter task number to delete : "))
    if 1 <= option <= len(tasks):
        removed = tasks.pop(option-1)
        print(f"task '{removed['title']}' deleted successfully")
    else:
        print("invalid task number")

def update_task():
    view_task()
    option = int(input("enter task number to update : "))
    if 1 <= option <= len(tasks):
        task = tasks[option-1]
        task['title'] = input(f"Enter new title ({task['title']}): ")
        task['description'] = input(f"Enter new description ({task['description']}): ")
        task['priority'] = input(f"Enter new priority ({task['priority']}): ")
        task['due_date'] = input(f"Enter new due_date ({task['due_date']}): ")
        print("Task updated successfully!")
    else:
        print("invalid task number")

while True:
    print("\n ---- Personal Task Manager ----")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")

    choice = input("enter the choice: ")

    if choice == "1" :
        view_task()
    elif choice == "2":
        add_task()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        complete_task()
    elif choice == "6":
        print("Existing Task Manager, Good Bye")
        break
    else:
        print("Invalid choice! please enter 1-6.")
    
    