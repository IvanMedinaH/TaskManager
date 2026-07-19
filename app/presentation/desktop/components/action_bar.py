import FreeSimpleGUI as GUI

class ActionBar:

    def __init__(self):

        self.layout = [
            [
                GUI.Button(
                    "New",
                    key="new_task",
                    visible=False
                ),

                GUI.Button(
                    "Edit",
                    key="edit_task",
                    visible=False
                ),

                GUI.Button(
                    "Delete",
                    key="delete_task",
                    visible=False
                )
            ]
        ]

    def view(self):
        return self.layout