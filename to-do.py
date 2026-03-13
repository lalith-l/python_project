import os

def todo_list():
    filename = "todos.txt"
    todos = load_todos(filename)
    
    while True:
        print("\n=== To-Do List ===")
        show_todos(todos)
        print("\nOptions:")
        print("1. Add task")
        print("2. Mark complete")
        print("3. Delete task")
        print("4. Save & Exit")
        
        choice = input("Choose option (1-4): ").strip()
        
        if choice == '1':
            task = input("Enter new task: ").strip()
            if task:
                todos.append({'task': task, 'done': False})
                print("Task added!")
        
        elif choice == '2':
            try:
                idx = int(input("Task number to complete: ")) - 1
                if 0 <= idx < len(todos):
                    todos[idx]['done'] = True
                    print("Task marked as complete!")
                else:
                    print("Invalid task number")
            except ValueError:
                print("Please enter a valid number")
        
        elif choice == '3':
            try:
                idx = int(input("Task number to delete: ")) - 1
                if 0 <= idx < len(todos):
                    removed = todos.pop(idx)
                    print(f"Deleted: {removed['task']}")
                else:
                    print("Invalid task number")
            except ValueError:
                print("Please enter a valid number")
        
        elif choice == '4':
            save_todos(todos, filename)
            print("Saved! Goodbye!")
            break
        
        else:
            print("Invalid option")

def load_todos(filename):
    todos = []
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line:
                        if line.startswith('[DONE] '):
                            todos.append({'task': line[7:], 'done': True})
                        else:
                            todos.append({'task': line, 'done': False})
        except:
            pass  # If file is corrupted, start fresh
    return todos

def save_todos(todos, filename):
    with open(filename, 'w') as f:
        for todo in todos:
            prefix = '[DONE] ' if todo['done'] else ''
            f.write(f"{prefix}{todo['task']}\n")

def show_todos(todos):
    if not todos:
        print("No tasks yet!")
        return
    
    for i, todo in enumerate(todos, 1):
        status = "✓" if todo['done'] else " "
        print(f"{i}. [{status}] {todo['task']}")
if __name__ == "__main__":
  todo_list()  # Replace with actual function name