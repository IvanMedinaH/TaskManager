from app.data.local.repository.task_repository import TaskRepository
import app.repository.repository_functions as repositoryFunctions


class EditTaskPriorityUseCase:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self, task_name:str, priority:str):
        if not repositoryFunctions.verify_task(task_name):
          return  False
        self.repository.edit_task_priority(task_name,priority)
        return True