tasks = []

while True:
    print("##### Menu #####")
    print("1. Add task")
    print("2. Remove task")
    print("3. Show tasks")
    print("4. Done or Exit ")

    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            while True:
                tasks.append(input("Enter task: "))
                print("Task added")
                add_another_Task = input("Do you want to add another task (y/n)?").lower()
                if add_another_Task == "y":
                    continue
                else:
                    break
        elif choice == 2:
            if len(tasks) == 0:
                print("No tasks added")
            else:
                print("Tasks :")
                for i , task in enumerate(tasks):
                    print(f"{i+1}- {task}")
                try:
                    removed_task = int(input("Choose task number to remove it: "))
                    task_to_remove = tasks[removed_task - 1]

                    if removed_task-1 not in len(tasks):
                        print("Error : index error ")
                        print("Try again")
                        continue
                    tasks.remove(task_to_remove)
                    print(f"{task_to_remove} task removed")
                except ValueError as e:
                    print("Error:",e)

        elif choice == 3:
            if not tasks:
                print("No tasks added")
            else:
                print("Tasks :")
                for i , task in enumerate(tasks):
                    print(f"{i+1}- {task}")
        elif choice == 4:
            print("Done ")
            break
        else:
            print("Invalid choice")

    except Exception as e:
        print("Error:",e)
        print("Try again")
