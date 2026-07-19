from dataclasses import dataclass
from typing import List


@dataclass
class Question:
    question: str
    alternatives:List[str]
    correct_answer: int

    @classmethod
    def parse_data(cls, data: dict) -> "Question":
        try:
            return cls(
                question=data["question_text"],
                alternatives=data["alternatives"],
                correct_answer=data["correct_answer"]
            )
        except KeyError as e:
            raise ValueError(f"Missing field: {e}")


    def evaluate_answer(self, user_answer:int)->bool:
        return self.correct_answer == user_answer