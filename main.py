import json
import sys

command = sys.argv[1]
def tasks_list():
    with open("data.json","r") as f:
        data = json.load(f)
    return print("Tasks list",data)
if command == "add":
    task = sys.argv[2]

    with open("data.json", "r") as f:
        data = json.load(f)
    data.append(task)

    with open("data.json", "w") as f:
        json.dump(data, f, indent=2)

    print("Task added:", task)
elif command == "del":
    task = sys.argv[2]
    with open("data.json", "r") as f:
        data = json.load(f)
    
    if not task in data:
        print("Wrong answer")
        sys.exit(1)
    data.remove(task)
    with open("data.json", "w") as f:
        json.dump(data, f, indent=2)
elif command == "show tasks":
    with open("data.json","r") as f:
        data = json.load(f)
    print("Tasks list")
    print("================")    
    for i,word in enumerate(data,1):
        print(i,":",word)
        print("================")