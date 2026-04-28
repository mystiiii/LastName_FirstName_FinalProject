import os

def display_tasks(task_list):
    print("\nTo-Do List")
    if len(task_list) == 0:
        print("No tasks")
    else:
        for i in range(len(task_list)):
            print(f"{i + 1}. {task_list[i]}")

def add_new_task(task_list):
    task = input("Enter a new task: ")
    if task.strip() != "":
        task_list.append(task)
        print("Added")
        return True
    else:
        print("Cannot be empty")
        return False

def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def main():
    tasks = []
    while True:
        display_tasks(tasks)
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Clear Screen")
        print("4. Exit")
        
        choice = input("Choice: ")
        
        if choice == '1':
            add_new_task(tasks)
        elif choice == '2':
            if len(tasks) == 0:
                print("No tasks")
            else:
                try:
                    num = int(input("Task number: "))
                    if 1 <= num <= len(tasks):
                        removed = tasks.pop(num - 1)
                        print(f"Removed {removed}")
                    else:
                        print("Invalid number")
                except ValueError:
                    print("Enter a number")
        elif choice == '3':
            clear_screen()
        elif choice == '4':
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
