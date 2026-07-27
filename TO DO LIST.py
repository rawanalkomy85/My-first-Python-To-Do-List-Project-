tasks = []

def menu():
    print("##### Menu #####")
    print("1. Add task")
    print("2. Remove task")
    print("3. Show tasks")
    print("4. Done or Exit ")

def add_task():
    while True:
        tasks.append(input("Enter task: "))
        print("Task added")
        while True:
            add_another_Task = input("Do you want to add another task (y/n)?").lower()
            if add_another_Task == "y":
                break
            elif add_another_Task == "n":
                return
            else:
                print("Invalid choice, try again")
                continue



def remove_task():
    if len(tasks) == 0:
        print("No tasks added")
    else:
        print("Tasks :")
        for i, task in enumerate(tasks):
            print(f"{i + 1}- {task}")
        try:
            while True:
                removed_task = int(input("Choose task number to remove it: "))


                if removed_task  > len(tasks):
                    print("Error : index error ")
                    print("Try again")
                    continue
                if removed_task  <= 0:
                    print("Error : you entered negative number or zero")
                    print("Try again")
                    continue

                task_to_remove = tasks.pop(removed_task - 1)
                print(f"{task_to_remove} task removed")

                if not tasks:
                    print("No Tasks left to remove")
                    break
                while True:
                    rem_again = input("Do you want to remove another task (y/n)?").lower()
                    if rem_again == "y":
                        break
                    elif rem_again == "n":
                        return
                    else:
                        print("Invalid choice, try again")
                        continue
        except ValueError as e:
            print("Error:", e)

def show_tasks():
    if not tasks:
        print("No tasks added")
    else:
        print("Tasks :")
        for i, task in enumerate(tasks):
            print(f"{i + 1}- {task}")

while True:
    menu()
    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            add_task()
        elif choice == 2:
            remove_task()
        elif choice == 3:
            show_tasks()
        elif choice == 4:
            print("Done ")
            break
        else:
            print("Invalid choice")

    except Exception as e:
        print("Error:",e)
        print("Try again")
