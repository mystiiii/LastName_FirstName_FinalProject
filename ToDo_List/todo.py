import os

def display_tasks(task_list):
    print("\n--- Your To-Do List ---")
    if len(task_list) == 0:
        print("No tasks right now!")
    else:
        # Loop to show tasks
        for i in range(len(task_list)):
            print(f"{i + 1}. {task_list[i]}")
    print("-----------------------")

def add_new_task(task_list):
    task = input("Enter a new task: ")
    if task.strip() != "":
        task_list.append(task)
        print("Task added successfully.")
        return True
    else:
        print("Task cannot be empty.")
        return False

def clear_screen():
    # Meaningful use of os module
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def main():
    tasks = []
    # Loop to keep the program running
    while True:
        display_tasks(tasks)
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Clear Screen")
        print("4. Exit")
        
        choice = input("Choose an option: ")
        
        # Conditionals for menu choice
        if choice == '1':
            add_new_task(tasks)
        elif choice == '2':
            if len(tasks) == 0:
                print("No tasks to remove.")
            else:
                try:
                    num = int(input("Enter task number to remove: "))
                    if 1 <= num <= len(tasks):
                        removed = tasks.pop(num - 1)
                        print(f"Removed task: {removed}")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")
        elif choice == '3':
            clear_screen()
        elif choice == '4':
            print("Exiting To-Do List. Have a productive day!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
