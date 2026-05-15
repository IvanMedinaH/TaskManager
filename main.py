# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import func.functions as functions
from func import TaskModel

"""Background"""
#.strip() — elimina espacios al inicio/final
#.lower() — convierte a minúsculas (acepta "Y" y "y")
#not in ["y", "n"] — rechaza cualquier cosa que no sea esas dos opciones


def get_yes_no_input(prompt):
    while True:
        user_input = input(prompt).strip().lower()
        if len(user_input) == 1 and user_input in ["y", "n"]:
            return user_input
        print("Invalid input. Please enter 'y' or 'n'.")


def taskManagerSetup():
    # Use a breakpoint in the code line below to debug your script.
    print(f"Welcome:")  # Press F9 to toggle the breakpoint.
    print()
    while True:
        task = functions.captureTaskName()
        priority = functions.captureTaskPriority(task)

        task = TaskModel.TareaModel(task, priority)
        print("CREATING NEW TASK")
        print(task.descripcion)

        functions.saveTask(task)
        functions.printTask()
        inputContinue = get_yes_no_input("Want to capture another task? [y/n]: ")
        if inputContinue == "n":
            break

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    taskManagerSetup()

