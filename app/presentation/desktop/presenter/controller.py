
class Controller:

    def __init__(
        self,
        create_task_use_case,
        edit_task_use_case,
        delete_task_use_case,
        get_all_tasks_use_case
    ):
        """Controller initialization"""
        self._create_task_use_case = create_task_use_case
        self._edit_task_use_case = edit_task_use_case
        self._delete_task_use_case = delete_task_use_case
        self._get_all_tasks_use_case = get_all_tasks_use_case

    def load_tasks(self):
        return self._get_all_tasks_use_case.execute()

    def create_task(self, task):
        return self._create_task_use_case.execute(task)

    def edit_task(self, task):
        return self._edit_task_use_case.execute(task)

    def delete_task(self, task):
        return self._delete_task_use_case.execute(task)