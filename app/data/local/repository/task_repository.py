from abc import ABC, abstractmethod
from typing import List

from app.domain.model.task_model import TaskModel


class TaskRepository(ABC):

    @abstractmethod
    def add_task(self, task:TaskModel):
        pass

    @abstractmethod
    def get_all_tasks(self):
        pass

    @abstractmethod
    def get_tasks(self)->List[TaskModel]:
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