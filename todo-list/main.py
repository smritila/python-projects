
# create an empty list to store tasks
tasks = []

def add_task(task):
    if task.strip() == "":
        return "Task cannot be empty. Please enter a valid task."
    else:
        tasks.append(task)
        return "Task added successfully!"

def view_tasks():
    if len(tasks) == 0:
        return "No tasks in the list."
    else:
        result = "\n--- Your Tasks ---"
        for i, task in enumerate(tasks, start=1):
            result += f"\n{i}.  {task}"
        return result

def get_menu_choice():
    print("\n--- To-Do List Menu ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")
    return input("Enter your choice: ")

if __name__ == "__main__":
    # variable to keep the program running
    running = True
    while running:
        choice = get_menu_choice()
        if choice == "1":
            task = input("Enter the task:")
            print(add_task(task))
        elif choice == "2":
            print(view_tasks())
        elif choice == "3":
           print("Goodbye!")
           running = False
        else:
            print("Invalid choice. Please enter 1, 2, or 3.") 




