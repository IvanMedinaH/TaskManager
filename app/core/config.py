import glob
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
print(BASE_DIR)

FILE_PATH_DATASOURCE = (BASE_DIR / "data"/ "local"/ "localstorage")
FILE_TASK_NAME ="tasklist.txt"
print(f"Path: {FILE_PATH_DATASOURCE}")

DATA = glob.glob(str(FILE_PATH_DATASOURCE) +"/*.csv")
QUESTIONS_PATH = glob.glob(str(FILE_PATH_DATASOURCE) +"/*.json")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON_PATH = os.path.join(BASE_DIR,"app","../../app/core", "icons", "to_do_list.ico")