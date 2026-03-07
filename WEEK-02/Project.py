class TODO:
    todos = []

    def add_todo(self):
        desc = input("Enter task name: ").strip()
        if not desc:
            print("Task cannot be empty.")
            return
        todo = {
            "id": len(self.todos) + 1,
            "desc": desc,
            "completed": False
        }
        self.todos.append(todo)
        print(f"Task '{desc}' added successfully.")

    def remove_todo(self):
        task_name = input("Enter task name to remove: ").strip()
        for todo in self.todos:
            if todo["desc"] == task_name:
                self.todos.remove(todo)
                print(f"Task '{task_name}' removed successfully.")
                return
        print("Task not found.")

    def display_todos(self):
        if not self.todos:
            print("No tasks in the list.")
            return
        print("\nTo-Do List")
        for todo in self.todos:
            status = "Completed" if todo["completed"] else "Pending"
            print(f"{todo['id']}. {todo['desc']} ({status})")

    def update_todo(self):
        old_task = input("Enter the task name to update: ").strip()
        for todo in self.todos:
            if todo["desc"] == old_task:
                new_desc = input("Enter the new task name: ").strip()
                if not new_desc:
                    print("Task cannot be empty.")
                    return
                todo["desc"] = new_desc
                print(f"Task updated from '{old_task}' to '{new_desc}'.")
                return
        print("Task not found.")



    def mark_completed(self):
        task_name = input("Enter task name to mark as completed: ").strip()
        for todo in self.todos:
            if todo["desc"] == task_name:
                if todo["completed"]:
                    print("Task is already completed.")
                else:
                    todo["completed"] = True
                    print("Task marked as completed.")
                return
        print("Task not found.")



    def completed_todos(self):
        completed = [todo for todo in self.todos if todo["completed"]]
        if not completed:
            print("No completed tasks available.")
            return
        print("\nCompleted Tasks")
        for i, todo in enumerate(completed, 1):
            print(f"{i}. {todo['desc']}")



    def incompleted_todos(self):
        pending = [todo for todo in self.todos if not todo["completed"]]
        if not pending:
            print("No pending tasks available.")
            return
        print("\nPending Tasks")
        for i, todo in enumerate(pending, 1):
            print(f"{i}. {todo['desc']}")

            

def main():
    t = TODO()

    while True:
        print("\n===== Personal Task Manager =====")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Show All Tasks")
        print("4. Update Task")
        print("5. Mark Task as Completed")
        print("6. Show Completed Tasks")
        print("7. Show Pending Tasks")
        print("q. Quit")
        
        choice = input("Enter your choice: ").strip().lower()

        if choice == "1":
            t.add_todo()


        elif choice == "2":
            t.remove_todo()



        elif choice == "3":
            t.display_todos()

        elif choice == "4":
            t.update_todo()

        elif choice == "5":
            t.mark_completed()


        elif choice == "6":
            t.completed_todos()


        elif choice == "7":
            t.incompleted_todos()


        elif choice == "q":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
