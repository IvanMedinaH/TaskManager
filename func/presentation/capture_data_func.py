from func.data import data_source

ONLY_TEXT_ERROR = "Insert only text for Tasks"
ONLY_CHAR_ERROR = "Invalid input. Use h (high), m (medium), or l (low)"
ONLY_INT_ERROR = "Insert only integer for the priority"

def capture_task_name():
    while True:
        task_name = input("enter a task name: \n")
        if task_name .isdigit():
            print(ONLY_TEXT_ERROR)
            continue
        return task_name

def capture_task_priority(taskName):
    while True:
        print("Priority: [high / medium / low]-[h/m/l]")
        user_Input = input(f"enter the priority of the task: {taskName} \n").strip().lower()
        if user_Input in ["h", "m", "l"]:
            return user_Input
        print(ONLY_CHAR_ERROR)


def print_task():
    print("TASK LIST:")
    for task in data_source.task_manager.get_all_tasks():
        print(task)


