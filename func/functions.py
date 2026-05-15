import func.DataSource as DataSource

ONLY_TEXT_ERROR = "Insert only text for Tasks"
ONLY_CHAR_ERROR = "Insert only a character for the priority"
ONLY_INT_ERROR = "Insert only integer for the priority"

def captureTaskName():
    str= input("enter a task name: \n")
    if str.isdigit():
        return print(ONLY_TEXT_ERROR)
    else:
        return str

def captureTaskPriority(taskName):
    print("Priority: [high / medium / low]-[h/m/l]")
    user_Input = input(f"enter the priority of the task: {taskName} \n").strip().lower()
    if user_Input.isdigit():
        return print(ONLY_CHAR_ERROR)
    elif len(user_Input) == 1 and user_Input in ["h", "m", "l"]:
        return user_Input


def saveTask(task_name):
    DataSource.TaskList.append(task_name)
    print("new task added")


def printTask():
    print("TASK LIST:")
    for task in DataSource.TaskList:
        print(task)
