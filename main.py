#python&domain
import app.domain.model.task_model as Model
import app.presentation.console.capture_data_func as Functions
import app.repository.repository_functions as repositoryFunctions
#UI
import app.presentation.desktop.menu.main_menu as MainMenu
import app.presentation.console.show_data as Display
#Manager&Impl
from app.data.local.impl.impl_file_task_manager import file_task_manager
from app.data.local.impl.question_manager import QuestionManager
from app.data.local.impl.tip_data_manager import TipDataManager
#UseCase
from app.domain.usecase.questions.get_all_questions_use_case import GetAllQuestionsUseCase
from app.domain.usecase.csv.get_csvdata_use_case import GetTipsUseCase
from app.domain.usecase.tasks.get_all_tasks_use_case import GetAllTasksUseCase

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
        option = MainMenu.menu.show_menu()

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
                else:
                    print("Task doesn't exist")
            case 4:
                task = Functions.capture_task_name()
                if repositoryFunctions.verify_task(task):
                    op_res = repositoryFunctions.delete_task(task.strip())
                    print(f"Task {task} deleted: {op_res}")
                else:
                    print("Task doesn't exist")
            case 5:
                data = GetAllTasksUseCase(file_task_manager).execute()
                #data = repositoryFunctions.get_all_task_from_file()
                Display.show_title("All tasks data:")
                Display.clean_task_list(data)
            case 6:
                inputContinue = "n"
            case 7:
                repository = TipDataManager()
                use_case1 = GetTipsUseCase(repository)
                tips = use_case1.execute()
                # encabezado
                print(f"{'Bill':>8} {'Tip':>6} {'Sex':<8} {'Smoker':<7} {'Day':<5} {'Meal':<8} {'Size':>4}")
                print("-" * 50)

                # filas
                for tip in tips:
                    print(f"{tip.total_bill:>8.2f} "
                          f"{tip.tip:>6.2f} "
                          f"{tip.sex:<8} "
                          f"{str(tip.smoker):<7} "
                          f"{tip.day:<5} "
                          f"{tip.meal_time:<8} "
                          f"{tip.size:>4}")

            case 8:
                question_repo = QuestionManager()
                use_case2 = GetAllQuestionsUseCase(question_repo)
                question_list = use_case2.execute()
                question_repo.print_question_list(question_list)


        Display.show_title("Want to perform another action? [y/n]: ")
        inputContinue = get_yes_no_input("")
        if inputContinue == "n":
            break



if __name__ == '__main__':
    task_manager_setup()
