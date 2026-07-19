from app.data.local.repository.task_repository import TaskRepository


class GetAllTasksUseCase:

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self)->list:
        result = self.repository.get_tasks()

        if not result:
            raise Exception("no tasks found")
        return result



