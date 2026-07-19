from app.domain.model.task_model import TaskModel
from app.presentation.desktop.components.dialogs.create_task_dialog import CreateTaskDialog
from app.presentation.desktop.components.dialogs.delete_task_dialog import DeleteTaskDialog
from app.presentation.desktop.components.dialogs.edit_priority_task_dialog import EditPriorityTask


class MainWindowCoordinator:

    def create_new_task(self):
        dialog = CreateTaskDialog()
        return dialog.show()

    def edit_priority_task(self, task:TaskModel|None=None):
        dialog = EditPriorityTask(task)
        return dialog.show()

    def delete_task(self, task:TaskModel|None=None):
        dialog = DeleteTaskDialog(task)
        return dialog.show()
#----------------------------------------------------------------





