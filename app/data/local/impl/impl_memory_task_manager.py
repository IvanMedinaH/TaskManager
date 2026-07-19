from typing import List

from app.data.local.repository.task_repository import TaskRepository
from app.domain.model.task_model import TaskModel
from app.domain.model.task_priority import Priority


class MemoryTaskManager(TaskRepository):
    """DATA SOURCE of the information
    it can be a list, a JSON, an api call, a database, etc. """

    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def get_all_tasks(self):
        return self.tasks

    def get_tasks(self) ->List[TaskModel]:
        tasks = []
        return tasks

    def task_by_name_exists(self, name):
        for task in self.tasks:
            if task.description == name:
                return True

        return False

    def remove_task(self, task_param):
        for task in self.tasks:
            if task.description == task_param:
                self.tasks.remove(task) #remove uses a value vs pop() uses an index to remove elements
                print("List updated")
                return True
        return False

    def edit_task_priority(self, name, priority):
        for task in self.tasks:
            if task.description == name:
                task.priority = priority
                print("priority updated")
                return

        print("Task not found")

    def update_task_status(self, name, status):
       for task in self.tasks:
           if task.description == name:
               task.completed = status
               print("status updated")
               return
       print("Task not found")

    def map_task_priority(self, priority):
        mapping = {
            "h": Priority.HIGH,
            "m": Priority.MEDIUM,
            "l": Priority.LOW
        }
        priority = mapping.get(priority)
        return priority


task_manager = MemoryTaskManager()
