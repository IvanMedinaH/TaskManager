from app.core.config import FILE_PATH_DATASOURCE
from app.data.local.repository.task_repository import TaskRepository


class FileTaskManager(TaskRepository):

    def __init__(self, file_path):
        self.file_path = file_path

    def add_task(self, task):
        with open(self.file_path,'a') as f:
            f.write(str(task) + "\n") #write the representation of the object as string calling to def __str__(self):
            f.close()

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


file_task_manager = FileTaskManager(FILE_PATH_DATASOURCE)