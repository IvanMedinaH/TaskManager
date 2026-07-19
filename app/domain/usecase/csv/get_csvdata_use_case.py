from typing import List

from app.data.local.repository.csv_data_repository import DataRepository
from app.domain.model.csv_data_model import TipCSV


class GetTipsUseCase:
    def __init__(self, repository: DataRepository):   #CONTRATO
        self.repository = repository

    def execute(self) -> List[TipCSV]:
        return self.repository.read_data()