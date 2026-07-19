from typing import List

from app.core.config import FILE_PATH_DATASOURCE, FILE_TASK_NAME
from app.data.local.mapper.task_mapper import TaskMapper
from app.data.local.repository.task_repository import TaskRepository
from app.domain.model.task_model import TaskModel


class FileTaskManager(TaskRepository):
    """
     Concrete implementation of the TaskRepository interface.

     This repository persists tasks in a plain text file. It is responsible
     for reading, writing, updating, and deleting task records stored in the
     configured file path.

     Implements:
         - TaskRepository

     Args:
         file_path (str | Path): Path to the text file used as the data source.
     """


    def __init__(self, file_path):
        self.file_path = file_path


    def get_tasks(self) -> List[TaskModel]:
        """
        get all tasks from the file that works as data source.
        Return: List[TaskModel]
        """
        tasks = []
        with open(self.file_path) as f:
            for line in f:
                tasks.append(TaskMapper.from_line(line))
            f.close()
        return tasks


    def add_task(self, task):
        with open(self.file_path,'a') as f:
            f.write(str(task) + "\n") #write the representation of the object as string calling to def __str__(self):

    def get_all_tasks(self):
        with open(self.file_path) as f:
            lines = f.readlines()
            f.close()
            return lines



    def task_by_name_exists(self, name):
        with open(self.file_path) as f:
            lines = f.readlines()
            for line in lines:
                task_name = line.split(":", 1)[1].split("|", 1)[0].lower()
                if task_name == name:
                    return True
        return False

    def remove_task(self, task):
        pass

    def edit_task_priority(self, name, priority):
        pass

    def update_task_status(self, name, status):
        pass

"""Use this instance outside for TaskRepositoryaccess"""
file_task_manager = FileTaskManager(FILE_PATH_DATASOURCE/FILE_TASK_NAME)