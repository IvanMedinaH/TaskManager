from unittest import case

import func.presentation.capture_data_func as Functions
import func.repository.repository_functions as repositoryFunctions
import func.usecase.show_all_task_use_case as showTask
import func.domain.task_model as Model

"""*Background Notes"""
#.strip() — elimina espacios al inicio/final
#.lower() — convierte a minúsculas (acepta "Y" y "y")
#not in ["y", "n"] — rechaza cualquier cosa que no sea esas dos opciones


def get_yes_no_input(prompt):
    while True:
        user_input = input(prompt).strip().lower()
        if len(user_input) == 1 and user_input in ["y", "n"]:
            return user_input
        print("Invalid input. Please enter 'y' or 'n'.")

def only_digits_input(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input.isdigit():
            return user_input
        print("only numbers allowed.")

def task_manager_setup():
    print(f"Welcome:")
    print()
    while True:
        print("1 -Capture Task")
        print("2 -Edit Task name")
        print("3 -Update status of task [Finished-True/False]")
        print("4 -Update priority")
        print("5 -Delete Task")
        print("6 -View all tasks")
        print("7 -Exit")
        option= only_digits_input("Select an option: ")
        inputContinue =""

        match int(option):
            case 1:
                task = Functions.capture_task_name()
                priority = Functions.capture_task_priority(task)

                task = Model.TaskModel(task, priority)
                print("CREATING NEW TASK")
                print(task.description)
                repositoryFunctions.save_task(task)
            case 2:
                task = Functions.capture_task_name()
                if repositoryFunctions.verify_task(task):
                    priority = Functions.capture_task_priority(task)
                    repositoryFunctions.edit_task_priority(task, priority)
                else:
                    print("Task doesn't exist")
            case 3:
                task = Functions.capture_task_name()
                status = Functions.capture_task_status(task)
                if repositoryFunctions.verify_task(task):
                    repositoryFunctions.update_task_status(task,status)

            case 4:
                """TODO: Update priority"""
            case 5:
                task = Functions.capture_task_name()
                if repositoryFunctions.verify_task(task):
                    op_res = repositoryFunctions.delete_task(task.strip())
                    print(f"Task {task} deleted: {op_res}")
                else:
                    print("Task doesn't exist")
            case 6:
                showTask.printTask()
            case 7:
                inputContinue = "n"

        inputContinue = get_yes_no_input("Want to perform another action? [y/n]: ")
        if inputContinue == "n":
            break



if __name__ == '__main__':
    task_manager_setup()
