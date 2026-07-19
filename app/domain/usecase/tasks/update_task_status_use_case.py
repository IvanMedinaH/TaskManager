from app.data.local.repository.task_repository import TaskRepository
import app.repository.repository_functions as repositoryFunctions

class UpdateTaskStatusUseCase:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self, task_name: str, task_status: str) -> bool:
        if not repositoryFunctions.verify_task(task_name):
            return False
        self.repository.update_task_status(task_name, task_status)
        return True