from abc import ABC, abstractmethod
from typing import List

from app.domain.model.question import Question


class QuestionRepository(ABC):
    @abstractmethod
    def get_question_list(self)->List[Question]:
        pass
    @abstractmethod
    def print_question_list(self,list:List[Question]):
        pass
    @abstractmethod
    def create_question(self, question: Question) -> bool:
        pass


