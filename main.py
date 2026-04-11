import json
import sys

def load_tasks():
    with open("data.json", "r") as f:
        return json.load(f)

def save_tasks(data):
    with open("data.json", "w") as f:
        json.dump(data, f, indent=2)

if len(sys.argv) < 2 or sys.argv[1] not in ["add", "del", "list"]:
    print("Usage: python main.py [add|del|list]")
    sys.exit(1)

command = sys.argv[1]

if command == "add":
    if len(sys.argv) < 3:
        print("Usage: python main.py add 'task'")
        sys.exit(1)

    task = sys.argv[2]
    data = load_tasks()
    data.append(task)
    save_tasks(data)

    print("Task added:", task)

elif command == "del":
    if len(sys.argv) < 3:
        print("Usage: python main.py del 'task'")
        sys.exit(1)

    task = sys.argv[2]
    data = load_tasks()

    if task not in data:
        print("Task not found")
        sys.exit(1)

    data.remove(task)
    save_tasks(data)

elif command == "list":
    data = load_tasks()

    print("Tasks list")
    print("================")
    for i, word in enumerate(data, 1):
        print(i, ":", word)
        print("================")