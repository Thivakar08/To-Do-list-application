tasks = []

def add_task():
    task = input("Enter the task: ")
    tasks.append(task)
    print(f"Task '{task}' added successfully!")

def remove_task():
    show_task()
    try:
        task_num = int(input("Enter the task number to remove: "))
        removed_task = tasks.pop(task_num - 1)
        print(f"Task '{removed_task}' removed successfully!")
    except (IndexError, ValueError):
        print("Invalid task number.")

def show_task():
    if not tasks:
        print("\nNo tasks in the list.")
    else:
        print("\nHere's your To-Do list:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def main():
    while True:
        print("\nOptions:")
        print("1. Add task")
        print("2. Remove task")
        print("3. Show tasks")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_task()
        elif choice == '2':
            remove_task()
        elif choice == '3':
            show_task()
        elif choice == '4':
            print("Exiting To-Do list. Bye!")
            break
        else:
            print("Invalid option. Try again!")

# Run the application
main()
