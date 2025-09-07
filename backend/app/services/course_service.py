from typing import List, Optional
from ..repositories.course_repo import CourseRepository
from ..schemas.course import Course, Topic
from ..utils.mappers import course_to_schema, topic_to_schema


class CourseService:
    def __init__(self, repo: CourseRepository):
        self.repo = repo

    def list_courses(self) -> List[Course]:
        return [course_to_schema(c) for c in self.repo.list_courses()]

    def get_course(self, course_id: str) -> Optional[Course]:
        c = self.repo.get_course(course_id)
        if not c:
            return None
        return course_to_schema(c)

    def list_topics(self, course_id: str) -> List[Topic]:
        return [topic_to_schema(t) for t in self.repo.list_topics(course_id)]
