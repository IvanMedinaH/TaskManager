import FreeSimpleGUI as GUI

from app.domain.model.task_model import TaskModel
from app.presentation.desktop.components.base_dialog import BaseDialog


class DeleteTaskDialog(BaseDialog):
    def __init__(self, task: TaskModel | None = None):
        self.task = task

    def title(self) -> str:
        return "Delete Task"

    def layout(self) -> list:
        return [
                [GUI.Text("Enter the task name to delete:")],
                [GUI.Input(key="-TASKNAME-")],
                [GUI.Push(), GUI.OK(), GUI.Cancel()]
                ]

    def process_result(self, values):
       pass