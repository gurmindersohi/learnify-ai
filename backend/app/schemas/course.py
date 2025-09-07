from pydantic import BaseModel
from typing import List


class Topic(BaseModel):
    id: str
    name: str


class Course(BaseModel):
    id: str
    title: str
    topics: List[Topic] = []

