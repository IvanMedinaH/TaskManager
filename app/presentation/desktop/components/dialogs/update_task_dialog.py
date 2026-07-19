import FreeSimpleGUI as GUI

from app.presentation.desktop.components.base_dialog import BaseDialog


class UpdateTaskDialog(BaseDialog):
	def layout(self) -> list:
		return [[GUI.Text("Edit a task name:")],
		        [GUI.Input(key="-TASKNAME-")],
		        [GUI.Text("Edit the priority of the task:")],
		        [GUI.Input(key="-PRIORITY-")],
		        [GUI.Text("Priority: [high / medium / low]-[h/m/l]", font=('helvetica', 8))],
		        [GUI.Text("Edit the status of task:")],
		        [GUI.Input(key="-COMPLETED-")],
		        [GUI.Text("Completed?: [True / False]", font=('helvetica', 8))],
		        [GUI.Push(), GUI.OK(), GUI.Cancel(),GUI.Button(button_text="Delete",enable_events=True)]
		        ]

	def title(self) -> str:
		return "Update Task or Delete"

	def process_result(self, values):
		pass