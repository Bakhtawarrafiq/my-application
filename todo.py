import datetime

# A list to store all todo items
todo_list = []

def add_todo():
    title = input("Enter the title of the To-Do: ").strip()
    date_str = input("Enter the date (YYYY-MM-DD): ").strip()
    try:
        # Convert string to date
        due_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
        todo = {
            "title": title,
            "date": due_date
        }
        todo_list.append(todo)
        print(" To-Do added successfully!")
    except ValueError:
        print(" Invalid date format. Please use YYYY-MM-DD.")

def view_todos():
    if not todo_list:
        print(" No To-Do items found.")
    else:
        print("\n Your To-Do List:")
        for idx, todo in enumerate(todo_list, start=1):
            print(f"{idx}. {todo['title']} (Due: {todo['date']})")
        print()

def delete_todo():
    view_todos()
    if not todo_list:
        return
    try:
        index = int(input("Enter the number of the To-Do to delete: "))
        if 1 <= index <= len(todo_list):
            removed = todo_list.pop(index - 1)
            print(f" Deleted To-Do: '{removed['title']}'")
        else:
            print(" Invalid number.")
    except ValueError:
        print(" Please enter a valid number.")

def delete_all_todos():
    confirm = input(" Are you sure you want to delete all To-Dos? (yes/no): ").lower()
    if confirm == "yes":
        todo_list.clear()
        print(" All To-Dos have been deleted.")
    else:
        print(" Deletion canceled.")

def menu():
    print("\n========== TO-DO APP ==========")
    print("1. Add To-Do")
    print("2. View To-Dos")
    print("3. Delete a To-Do")
    print("4. Delete All To-Dos")
    print("5. Exit")
    print("")

while True:
    menu()
    choice = input("Select an option (1-5): ").strip()
    if choice == "1":
        add_todo()
    elif choice == "2":
        view_todos()
    elif choice == "3":
        delete_todo()
    elif choice == "4":
        delete_all_todos()
    elif choice == "5":
        print(" Exiting To-Do App. Goodbye!")
        break
    else:
        print(" Invalid choice. Please enter a number between 1 and 5.")