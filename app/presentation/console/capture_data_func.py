ONLY_TEXT_ERROR = "Insert only text for Tasks"
ONLY_CHAR_ERROR = "Invalid input. Use h (high), m (medium), or l (low)"
ONLY_INT_ERROR = "Insert only integer for the priority"
ONLY_TRUE_FALSE_ERROR = "Insert only true or false"

"""Use this functions only to capture TASK NAMES or PRIORITY
as this contains specific instructions embedded in the action performed
"""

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
        user_input = input(f"enter the priority of the task: {taskName} \n").strip().lower()
        if user_input in ["h", "m", "l"]:
            return user_input
        print(ONLY_CHAR_ERROR)

def capture_task_status(taskName):
    #dictionary
    mapping = {
        "t": True,
        "f": False,
    }
    while True:
        print("Status: [True / False]-[T/F/t/f]")
        user_input = input(f"enter the status of the task: {taskName} \n").strip().lower()
        if user_input in mapping:
            return mapping[user_input]
        print(ONLY_TRUE_FALSE_ERROR)