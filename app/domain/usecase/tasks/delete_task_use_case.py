import app.repository.repository_functions as repositoryFunctions
from app.data.local.repository.task_repository import TaskRepository

class DeleteTaskUseCase:

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self, task_name:str):
        if not repositoryFunctions.verify_task(task_name):
            return False
        self.repository.remove_task(task_name.strip())
        return True
