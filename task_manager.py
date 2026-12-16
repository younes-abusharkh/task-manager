"""Task Manager - a Python command-line to-do list.

Tasks are saved to tasks.txt so they stay after closing the program.
"""
import os

FILE = "tasks.txt"


def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


def save_tasks(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")


def show(tasks):
    if not tasks:
        print("No tasks yet.")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")


def main():
    tasks = load_tasks()
    while True:
        print("\n1. Show tasks  2. Add task  3. Mark done  4. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            show(tasks)
        elif choice == "2":
            text = input("Task: ").strip()
            if text:
                tasks.append("[ ] " + text)
                save_tasks(tasks)
                print("Added.")
        elif choice == "3":
            show(tasks)
            try:
                n = int(input("Task number: ")) - 1
                tasks[n] = tasks[n].replace("[ ]", "[x]", 1)
                save_tasks(tasks)
                print("Marked as done.")
            except (ValueError, IndexError):
                print("Invalid number.")
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
