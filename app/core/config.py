import glob
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
print(BASE_DIR)

FILE_PATH_DATASOURCE = (BASE_DIR / "data"/ "local"/ "localstorage")
print(f"Path: {FILE_PATH_DATASOURCE}")

DATA = glob.glob(str(FILE_PATH_DATASOURCE) +"/*.csv")
print(DATA)
