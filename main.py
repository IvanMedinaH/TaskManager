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


def task_manager_setup():
    print(f"Welcome:")
    print()
    while True:
        task = Functions.capture_task_name()
        priority = Functions.capture_task_priority(task)

        task = Model.TaskModel(task, priority)
        print("CREATING NEW TASK")
        print(task.descripcion)

        repositoryFunctions.save_task(task)
        showTask.printTask()
        inputContinue = get_yes_no_input("Want to capture another task? [y/n]: ")
        if inputContinue == "n":
            break

if __name__ == '__main__':
    task_manager_setup()
