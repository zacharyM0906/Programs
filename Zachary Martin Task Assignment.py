import csv

task_list = [

]


class parent_task:
    def __init__(self,name,description):
        self.name = name
        self.description = description
        self.severity = None

class emergency_task(parent_task):
    def __init__(self,name,description,severity):
        super().__init__(name,description)
        self.severity = int(severity)

with open("task_assignment.csv", "r") as file:
    reader = csv.reader(file)
    tasks = list(reader)

for row in tasks:
    if len(row) == 2:
        task_list.append(parent_task(row[0], row[1]))
    elif len(row) > 2:
        task_list.append(emergency_task(row[0], row[1], row[2]))





def task_availability():
    if task_list == []:
        print("There are no tasks available right now.")
    else:
        for task in task_list:
            if task.severity:
                print(f"The current available tasks are: {task.name} and the severity is: {task.severity}")
            else:
                print(f"The current available tasks are: {task.name}")

def task_search(name):
    for task in task_list:
        if task.name == name:
            return task
        
def task_sort():
    task_list.sort(key=lambda task: task.name)
    print("You have successfully sorted the tasks by name")




undo_system = []

def add_task(parent_task):
    task_list.append(parent_task)
    undo_system.append(parent_task)

def undo_task():
    if undo_system:
        task = undo_system.pop()
        task_list.remove(task)
        print(f"You have successfully removed {task.name}")
    else:
        print("There are no tasks to be undone")



def save_task_to_csv():
    with open("task_assignment.csv","w", newline = "") as file:
        writer = csv.writer(file)
        for task in task_list:
            if task.severity is not None:
                writer.writerow([task.name,task.description, task.severity])
            else:
                writer.writerow([task.name, task.description])
    print("You have saved the task successfully")



while True:
    print("These are the following choices: \n 1 View Tasks \n 2 Add Task \n 3 Add Emergency Task \n 4 Search for Tasks \n 5 Sort Tasks \n 6 Save \n 7 Undo Task \n 8 Exit")
    user_choice = input("Please enter a number: ")

    if user_choice == "1":
        task_availability()
    
    elif user_choice == "2":
        task_name = input("Enter the name of the task: ")
        task_description = input("Describe the task: ")
        add_task(parent_task(task_name,task_description))

    elif user_choice == "3":
        emergency_task_name = input("Enter the name of the task: ")
        emergency_task_description = input("Describe the task: ")
        emergency_task_severity = input("Rank the severity of this task from 1-3, 1 being the most severe: ")

        if emergency_task_severity == "1" or emergency_task_severity =="2" or emergency_task_severity== "3":
            add_task(emergency_task(emergency_task_name,emergency_task_description,emergency_task_severity))
        else:
            print("Invalid choice selected")

    elif user_choice == "4":
        search_for_task_name = input("Enter the name of the task you want to search: ")
        task = task_search(search_for_task_name)
        if task:
            print(f"{task.name} was found ")
        else:
            print("That task was not found")

    elif user_choice == "5":
        task_sort()

    elif user_choice == "6":
        save_task_to_csv()

    elif user_choice == "7":
        undo_task()

    elif user_choice == "8":
        print("Exiting Program")
        break

    else:
        print("You selected an invalid choice, please try again")






