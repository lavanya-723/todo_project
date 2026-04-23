def show_menu():
    print("\n===== TO-DO LIST =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")


def view_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("No tasks found.")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task.strip()}")

    except FileNotFoundError:
        print("File not found")


def add_task():
    task = input("Enter task: ")
    with open("tasks.txt", "a") as file:
        file.write(task + "\n")
    print("Task added")


def delete_task():
    view_tasks()

    num = int(input("Enter task number to delete: "))

    with open("tasks.txt", "r") as file:
        tasks = file.readlines()

    if 1 <= num <= len(tasks):
        tasks.pop(num - 1)

        with open("tasks.txt", "w") as file:
            file.writelines(tasks)

        print("Task deleted")
    else:
        print("Invalid number")


while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Goodbye")
        break
    else:
        print("Invalid choice")