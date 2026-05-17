import func.repository.repository_functions as RepositoryFunctions

def printTask():
    print("TASK LIST:")
    for task in RepositoryFunctions.get_all_tasks():
        print(task.__str__())