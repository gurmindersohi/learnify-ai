from ..models.domain import (
    CourseModel,
    TopicModel,
    QuestionModel,
    FlashcardModel,
    SessionModel,
)
from ..schemas.course import Course, Topic
from ..schemas.question import QuestionPublic, QuestionOption
from ..schemas.flashcard import Flashcard
from ..schemas.session import Session


def topic_to_schema(t: TopicModel) -> Topic:
    return Topic(id=t.id, name=t.name)


def course_to_schema(c: CourseModel) -> Course:
    return Course(id=c.id, title=c.title, topics=[topic_to_schema(t) for t in c.topics])


def question_to_public(q: QuestionModel) -> QuestionPublic:
    return QuestionPublic(
        id=q.id,
        course_id=q.course_id,
        topic_id=q.topic_id,
        type=q.type,
        stem=q.stem,
        options=[QuestionOption(id=o.id, text=o.text) for o in q.options],
        difficulty=q.difficulty,
        rationale=q.rationale,
    )


def flashcard_to_schema(f: FlashcardModel) -> Flashcard:
    return Flashcard(id=f.id, course_id=f.course_id, topic_id=f.topic_id, front=f.front, back=f.back, due_at=f.due_at)


def session_to_schema(s: SessionModel) -> Session:
    return Session(id=s.id, user_id=s.user_id, course_id=s.course_id, mode=s.mode, questions=s.questions, status=s.status)

