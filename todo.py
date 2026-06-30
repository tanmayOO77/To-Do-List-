my_tasks = []

def add_task():
    task = input("Enter a task to add: ")
    my_tasks.append(task)
    print(f"Task '{task}' added successfully!")

def view_tasks():
    if len(my_tasks) == 0:
        print("No tasks found.")
    else:
        print("\nYour To-Do List:")
        for index, task in enumerate(my_tasks):
            print(f"{index + 1}. {task}")

def main():
    while True:
        print("\n----- TO-DO LIST MENU -----")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
