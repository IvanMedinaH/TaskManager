from typing import List
import FreeSimpleGUI as GUI


class DataTable:
    KEY = "TASK_DATA_TABLE"

    headings = ["Description", "Priority", "Completed"]

    def __init__(self, headings:List):
        self.tasks = []

        self.table = GUI.Table(
            values=[],
            headings=headings,
            key=self.KEY,
            auto_size_columns=True,
            expand_x=True,
            expand_y=True,
            enable_events=True,
        )

    def view(self):
        return self.table

    def update(self, tasks):
        """update the table with new tasks received
        :param tasks: list of tasks"""
        self.tasks = tasks

        data = [
            [t.description, t.priority, t.completed]
            for t in tasks
        ]

        self.table.update(values=data)

    def selected_task(self, values):
        indexes = values[self.KEY]

        if not indexes:
            return None

        return self.tasks[indexes[0]]
