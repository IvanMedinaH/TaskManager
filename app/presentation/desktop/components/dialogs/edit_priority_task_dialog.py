import FreeSimpleGUI as GUI

from app.domain.model.task_model import TaskModel
from app.presentation.desktop.components.base_dialog import BaseDialog


class EditPriorityTask(BaseDialog):

    def __init__(self, task: TaskModel | None = None):
        self.task = task

    def title(self):
        return "Edit Priority Task"

    def layout(self) -> list:
        description = ""
        priority = ""

        if self.task is not None:
            description = self.task.description
            priority = self.task.priority

        return [[GUI.Text("Enter a task name:")],
                [GUI.Input(default_text=description, key="-TASKNAME-")],
                [GUI.Text("Edit the priority of the task:")],
                [GUI.Input(default_text=priority, key="-PRIORITY-")],
                [GUI.Text("Priority: [high / medium / low]-[h/m/l]", font=('helvetica', 8))],
                [GUI.Push(), GUI.OK(), GUI.Cancel()]
                ]

    def process_result(self, values):
        return (
            values["-TASKNAME-"],
            values["-PRIORITY-"]
        )