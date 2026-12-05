from typing import List

from pydantic import BaseModel


class Lesson(BaseModel):
    id: int
    title: str
    icon: str
    description: str
    intro: str
    body: str
    tip: str
    code: List[str]
    question: str
    options: List[str]
    answer: int
    explanation: str


class ProgressOut(BaseModel):
    completed: List[int]