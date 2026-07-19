from abc import ABC, abstractmethod

from app.domain.model.csv_data_model import TipCSV


class DataRepository(ABC):
    @abstractmethod
    def read_data(self)->list[TipCSV]:
        pass
    @abstractmethod
    def write_data(self, tip:TipCSV):
        pass
