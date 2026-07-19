import json
from typing import List

from app.core.config import QUESTIONS_PATH
from app.data.local.repository.question_repository import QuestionRepository
from app.domain.model.question import Question


class QuestionManager(QuestionRepository):
    def get_question_list(self) -> List[Question]:
        questions : List[Question]
        with open(QUESTIONS_PATH[0], mode='r') as file:
            data= json.load(file)
        return [
            Question(
                question=item["question"],
                alternatives=item["alternatives"],
                correct_answer=item["correct_answer"]
            )
            for item in data["questions"]
        ]

    def print_question_list(self, questions: List[Question]):
        for item in questions:
            print(item.question)
            for index, alternative in enumerate(item.alternatives):
                print(f"{index + 1}: {alternative}")

    def create_question(self, question: Question) -> bool:
        pass

