import FreeSimpleGUI as GUI

from app.presentation.desktop.components.base_dialog import BaseDialog


class CreateTaskDialog(BaseDialog):

    def title(self):
        return "Create Task"

    def layout(self):
        return [[GUI.Text("Enter a task name:")],
                  [GUI.Input(key="-TASKNAME-")],

                  [GUI.Text("Enter the priority of the task:")],
                  [GUI.Input(key="-PRIORITY-")],
                  [GUI.Text("Priority: [high / medium / low]-[h/m/l]", font=('helvetica', 8))],
                  [GUI.Push(), GUI.OK(), GUI.Cancel()]
                  ]

    def process_result(self, values):
        return (
            values["-TASKNAME-"],
            values["-PRIORITY-"]
        )

