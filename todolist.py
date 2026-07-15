tasks = []

def load_tasks():
    try:
        file = open("tasks.txt", "r", encoding="utf-8")
        for line in file:
            tasks.append(line.strip())
        file.close()
    except FileNotFoundError:
        pass

def save_tasks():
    file = open("tasks.txt", "w", encoding="utf-8")
    for task in tasks:
        file.write(task + "\n")
    file.close()

def show_tasks():
    if len(tasks) == 0:
        print("\nTaks manager is empty.\n")
    else:
        print("\nTasks:")
        for i in range(len(tasks)):
            print(i + 1, "-", tasks[i])
        print()

def add_task():
    task = input("Type a new task ")
    tasks.append(task)
    save_tasks()
    print("A task is added.\n")

def delete_task():
    show_tasks()

    if len(tasks) == 0:
        return

    try:
        number = int(input("Which task you want to delte? "))

        if number >= 1 and number <= len(tasks):
            tasks.pop(number - 1)
            save_tasks()
            print("Task deleted.\n")
        else:
            print("Unknown task.\n")

    except ValueError:
        print("Type a number:.\n")

def change_position():
    show_tasks()

    if len(tasks) < 2:
        print("Not enough tasks to change places.\n")
        return

    try:
        first = int(input("First task number: "))
        second = int(input("Second task number: "))

        if first >= 1 and first <= len(tasks) and second >= 1 and second <= len(tasks):
            tasks[first - 1], tasks[second - 1] = tasks[second - 1], tasks[first - 1]
            save_tasks()
            print("Place is changed.\n")
        else:
            print("Unknown number.\n")

    except ValueError:
        print("Type a number.\n")

def edit_task():
    show_tasks()

    if len(tasks) == 0:
        return

    try:
        number = int(input("Which task to change? "))

        if number >= 1 and number <= len(tasks):
            new_task = input("New task: ")
            tasks[number - 1] = new_task
            save_tasks()
            print("task is changed succesfully .\n")
        else:
            print("Wrong task.\n")

    except ValueError:
        print("Type a number.\n")

def main():

    load_tasks()

    while True:

        print(" To do list")
        print("0 - Leave")
        print("1 - Show tasks")
        print("2 - Add a task")
        print("3 - Delete a task")
        print("4 - Change task position")
        print("5 - Remake a taks")

        try:
            choice = int(input("Ur choice: "))
            if choice == 0:
                print("Bye!")
                break

            elif choice == 1:
                show_tasks()

            elif choice == 2:
                add_task()

            elif choice == 3:
                delete_task()

            elif choice == 4:
               change_position()
            
            elif choice == 5:
                edit_task()

            else:
                print("Choose between 0 and 5.\n")

        except ValueError:
            print("Type a number.\n")

main()