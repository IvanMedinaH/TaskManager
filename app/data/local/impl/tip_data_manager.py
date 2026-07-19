from typing import List

from app.data.local.repository.csv_data_repository import DataRepository
from app.domain.model.csv_data_model import TipCSV
from app.core.config import DATA as CSV_PATH
from app.data.local.mapper import csv_data_to_csvtip as CSVTipMapper
import csv

class TipDataManager(DataRepository):

    def read_data(self) -> List[TipCSV]:
        tips: List[TipCSV] = []
        with open(CSV_PATH[0]) as csv_file:
            csv_reader = csv.DictReader(csv_file)
            tips= CSVTipMapper.map_csvdata_to_csvtip(csv_reader)
        return tips


    def write_data(self, tip: TipCSV):
        pass
