import time
from dataclasses import dataclass
from enum import Enum
from typing import List


class Sex(Enum):
    Male = "Male"
    Female = "Female"
    NONE = "Unknown"

class WeekDay(Enum):
    Monday = "Mon"
    Tuesday = "Tue"
    Wednesday = "Wed"
    Thursday = "Thur"
    Friday = "Fri"
    Saturday = "Sat"
    Sunday = "Sun"

class MealTime(Enum):
    Dinner = "Dinner"
    Lunch = "Lunch"

@dataclass
class TipCSV:
    def __init__(self,
                 bill:float=0.0,
                 tip:float=0.0,
                 sex:str = Sex.NONE.value,
                 smoker:bool=False,
                 day:str = WeekDay.Monday.value,
                 size:int=0,
                 meal_time :str = MealTime.Dinner.value):
        self.total_bill:float = bill
        self.tip:float = tip
        self.sex:str = sex
        self.smoker:bool = smoker
        self.day:str = day
        self.size:int = size
        self.meal_time :str = meal_time
        self.timestamp:str = time.strftime("%b/%d/%y-:-%H:%M:%S")

class Tips:
    def __init__(self,tips:List[TipCSV]):
        self.TipsCSV = tips




