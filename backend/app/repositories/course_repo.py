from typing import List, Optional
from .db import db
from ..models.domain import CourseModel, TopicModel


class CourseRepository:
    def list_courses(self) -> List[CourseModel]:
        return list(db.courses.values())

    def get_course(self, course_id: str) -> Optional[CourseModel]:
        return db.courses.get(course_id)

    def list_topics(self, course_id: str) -> List[TopicModel]:
        c = db.courses.get(course_id)
        return c.topics if c else []

