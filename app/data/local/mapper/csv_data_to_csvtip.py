import csv
from typing import List

from app.domain.model.csv_data_model import TipCSV


def map_csvdata_to_csvtip(csv_reader: csv.DictReader[str])-> List[TipCSV]:
    tips: List[TipCSV] = []
    for row in csv_reader:
        tip_obj = TipCSV(
            bill=float(row["total_bill"]),  # "16.99" -> 16.99
            tip=float(row["tip"]),  # "1.01"  -> 1.01
            sex=row["sex"],  # ya es string, queda igual
            smoker=row["smoker"] == "Yes",  # "No"->False, "Yes"->True
            day=row["day"],
            meal_time=row["time"],  # columna 'time' del CSV
            size=int(row["size"]),  # "2" -> 2
        )
        tips.append(tip_obj)
    return  tips
