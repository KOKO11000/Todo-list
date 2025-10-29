todo_list = []

def add_task(tasks: list, task: str) -> None:
    add_mission = tasks.append(task)
    return add_mission


def show_all_tasks(tasks: list) -> None:
    if len(tasks) == 0:
        print("Your todo_list is empty!")
    else:  
        for index, ellament in enumerate(tasks + 1):
            print(index,".",ellament)
    

def get_user_choice() -> str:
    options = ["1", "2","3","4","5"]
    print("""
          1. Add task
          2. Show all tasks
          3. Delete task(Not currently available)
          4. Edit task (Not currently available)
          5. Exit
          """)
    user_choice = input("Enter your choice: ")
    if(user_choice not in options ):
        print("Wrong choice, enter valid choice!")
        return get_user_choice()
    return user_choice
    
def get_user_input(msg: str):
    return input(msg)