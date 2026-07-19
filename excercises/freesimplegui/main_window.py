import FreeSimpleGUI as GUI
from app.core.config import ICON_PATH
from app.presentation.desktop.components.action_bar import ActionBar
#UI
from app.presentation.desktop.uicoordinator.MainWindowCoordinator import MainWindowCoordinator
from app.presentation.desktop.menu.top_menu import top_menu as TopMenu
from app.presentation.desktop.components.data_table import DataTable
from app.presentation.desktop.containers.container import Container
#Manager
from app.data.local.impl.impl_file_task_manager import file_task_manager
from app.presentation.desktop.presenter.controller import Controller
#Usecase
from app.domain.usecase.tasks.create_task_use_case import CreateTaskUseCase
from app.domain.usecase.tasks.delete_task_use_case import DeleteTaskUseCase
from app.domain.usecase.tasks.get_all_tasks_use_case import GetAllTasksUseCase
from app.domain.usecase.tasks.update_task_status_use_case import UpdateTaskStatusUseCase

headings = ["Description", "Priority", "Completed"]
table= DataTable(headings=headings)
action_bar = ActionBar()
LAYOUT = [
    [TopMenu],
    [action_bar.view()],
    [Container.main(layout=[table.view()])]
]
window = GUI.Window(
    icon=ICON_PATH,
    title='Main window app with menu',
    layout=LAYOUT,
    size=(450, 450),
    resizable=True,
    finalize=True,
)
coordinator = MainWindowCoordinator(
    #controller
)

commands = {
    "new_task": lambda: coordinator.create_new_task(),

    "edit_task": lambda:
        coordinator.edit_priority_task(current_task)
        if current_task else None,

    "delete_task": lambda:
        coordinator.delete_task()
        if current_task else None,
}

controller = Controller(
    get_all_tasks_use_case=GetAllTasksUseCase(file_task_manager),
    create_task_use_case=CreateTaskUseCase(file_task_manager),
    edit_task_use_case=UpdateTaskStatusUseCase(file_task_manager),
    delete_task_use_case=DeleteTaskUseCase(file_task_manager),
)
tasks = controller.load_tasks()
table.update(tasks)
current_task = None
while True:
    event, values = window.read()

    if event in (GUI.WIN_CLOSED, "exit"):
        break

    event = event.split("::")[-1]
    print(f"Event: {event}")

    if event == DataTable.KEY:
        current_task = table.selected_task(values)

        window["new_task"].update(visible=True)
        window["edit_task"].update(visible=True)
        window["delete_task"].update(visible=True)

        if current_task:
            print(current_task.description)
            print(current_task.priority)
            print(current_task.completed)

        continue

    # -------------------------------------------------
    # NEW TASK
    # -------------------------------------------------

    if event == "new_task":

        result = coordinator.create_new_task()

        if result:
            controller.create_task(result)

            table.update(controller.load_tasks())

        continue

    # -------------------------------------------------
    # EDIT TASK
    # -------------------------------------------------

    if event == "edit_task":

        if current_task is None:
            GUI.popup_error("Please select a task first.")
            continue

        result = coordinator.edit_priority_task(current_task)

        if result:
            controller.edit_task(result)

            table.update(controller.load_tasks())

        continue

    # -------------------------------------------------
    # DELETE TASK
    # -------------------------------------------------

    if event == "delete_task":

        if current_task is None:
            GUI.popup_error("Please select a task first.")
            continue

        result = coordinator.delete_task(current_task)

        if result:
            controller.delete_task(result)

            table.update(controller.load_tasks())


window.close()


