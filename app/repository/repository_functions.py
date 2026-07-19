import app.data.local.impl.impl_memory_task_manager as DataSource
import app.data.local.impl.impl_file_task_manager as LocalDataSource

def save_task(task):
    DataSource.task_manager.add_task(task)
    LocalDataSource.file_task_manager.add_task(task)

def get_all_tasks():
    return DataSource.task_manager.get_all_tasks()

def get_all_task_from_file():
    query_res = LocalDataSource.file_task_manager.get_all_tasks()
    return query_res

def edit_task_priority(task_name, priority):
    DataSource.task_manager.edit_task_priority(task_name, priority)

def update_task_status(task_name, status):
    DataSource.task_manager.update_task_status(task_name, status)

def verify_task(task_name):
    query_res = DataSource.task_manager.task_by_name_exists(task_name)
    return query_res

def delete_task(task_name):
    query_res = DataSource.task_manager.remove_task(task_name)
    return query_res

def print_task():
    print("TASK LIST:")
    for task in DataSource.task_manager.get_all_tasks():
        print(task)
