from abc import ABC, abstractmethod


class TaskRepository(ABC):

    @abstractmethod
    def add_task(self, task):
        pass

    @abstractmethod
    def get_all_tasks(self):
        pass

    @abstractmethod
    def task_by_name_exists(self, name:str):
        pass

    @abstractmethod
    def remove_task(self, task_name):
        pass

    @abstractmethod
    def edit_task_priority(self, name, priority):
        pass

    @abstractmethod
    def update_task_status(self, name, status):
        pass