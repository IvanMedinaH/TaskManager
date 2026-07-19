import app.repository.repository_functions as repositoryFunctions
import app.domain.model.task_model as Model

class CreateTaskUseCase:
    def __init__(self, repository: repositoryFunctions):
        self.repository = repository

    def execute(self, task_name:str, priority:str):
        if not repositoryFunctions.verify_task(task_name):
            return False

        task = Model.TaskModel(task_name, priority)
        repositoryFunctions.save_task(task)
