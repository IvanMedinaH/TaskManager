from typing import List

from app.data.local.repository.question_repository import QuestionRepository
from app.domain.model.question import Question


class GetAllQuestionsUseCase:
    def __init__(self, repo: QuestionRepository):
        self.repo = repo

    def execute(self)->List[Question]:
        return self.repo.get_question_list()