import func.data.data_source as DataSource

def save_task(task):
    DataSource.task_manager.add_task(task)

def retrieve_task(task_name):
    for task in DataSource.TaskList:
        if task.name == task_name:
            return task

def get_all_tasks():
    return DataSource.task_manager.get_all_tasks()
