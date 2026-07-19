from typing import List
from colorama import init, Fore

def show_data(data:List):
    for task in data:
        print(f"{Fore.GREEN}{task}")

def show_instruction_title(title:str, color:str):
    print(f"{color}{title}")


def show_title(title:str):
    print(f"{Fore.RED}{title}")

def clean_task_list(task_list: List):
    clean_task_list = [task.split(":", 1)[1].split("|", 1)[0].lower()  for task in task_list]
    show_data(clean_task_list)