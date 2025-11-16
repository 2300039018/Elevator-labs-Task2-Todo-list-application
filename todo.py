
import os

def todo_app():
    tasks_file = 'tasks.txt'
    tasks = []
    if os.path.exists(tasks_file):
        with open(tasks_file, 'r') as f:
            tasks = [line.strip() for line in f if line.strip()]
    
    while True:
        print("\n--- To-Do List ---")
        print("1. Add | 2. View | 3. Remove | 4. Quit")
        choice = input("Choose (1-4): ").strip()
        
        if choice == '1':
            task = input("Task: ").strip()
            if task:
                tasks.append(task)
                print(f"Added: {task}")
        elif choice == '2':
            if not tasks:
                print("No tasks.")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")
        elif choice == '3':
            if not tasks:
                print("No tasks.")
                continue
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            try:
                idx = int(input("Remove # (1-based): ")) - 1
                if 0 <= idx < len(tasks):
                    removed = tasks.pop(idx)
                    print(f"Removed: {removed}")
                else:
                    print("Invalid index.")
            except ValueError:
                print("Invalid input.")
        elif choice == '4':
            break
        else:
            print("Invalid choice.")
            continue
        
        
        if choice in ('1', '3') and tasks:
            with open(tasks_file, 'w') as f:
                for task in tasks:
                    f.write(task + '\n')
    
    if tasks:
        with open(tasks_file, 'w') as f:
            for task in tasks:
                f.write(task + '\n')
    print("Goodbye!")


todo_app()