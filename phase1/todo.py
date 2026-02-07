from task import Task

tasks = []  # This will store all Task objects

def show_menu():
    print("\n--- TODO APP ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Mark complete")
    print("6. Exit")

def add_task():
    title = input("Enter task title: ")
    tasks.append(Task(title))
    print("Task added!")

def view_tasks():
    if not tasks:
        print("No tasks yet!")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

def update_task():
    view_tasks()
    if not tasks:
        return
    num = int(input("Enter task number to update: "))
    if 1 <= num <= len(tasks):
        new_title = input("Enter new title: ")
        tasks[num-1].title = new_title
        print("Task updated!")
    else:
        print("Invalid task number!")

def delete_task():
    view_tasks()
    if not tasks:
        return
    num = int(input("Enter task number to delete: "))
    if 1 <= num <= len(tasks):
        removed = tasks.pop(num-1)
        print(f"Deleted task: {removed.title}")
    else:
        print("Invalid task number!")

def mark_complete():
    view_tasks()
    if not tasks:
        return
    num = int(input("Enter task number to mark complete: "))
    if 1 <= num <= len(tasks):
        tasks[num-1].completed = True
        print("Task marked complete!")
    else:
        print("Invalid task number!")

def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            mark_complete()
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again!")

if __name__ == "__main__":
    main()
