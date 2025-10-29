from todo_list import *

def main() -> None:
    while True:
        user_choiced = get_user_choice()
        if user_choiced == "1":
            input_user = get_user_input("enter your task: ")
            add_task(todo_list,input_user)
        elif user_choiced == "2":
            show_all_tasks(todo_list)
        elif user_choiced == "3":
            print("Delete: Not valiataded yet")
        elif user_choiced == "4":
            print("Edit: Not valiataded yet")
        elif user_choiced == "5":
            print("Goodbye until next time ☻ ")
            break

if __name__ == "__main__":
    main()
            