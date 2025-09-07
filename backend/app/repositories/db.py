import time
from typing import Dict, List
from ..models.domain import (
    CourseModel,
    TopicModel,
    QuestionModel,
    QuestionOptionModel,
    FlashcardModel,
    SessionModel,
    DocumentModel,
)


class InMemoryDB:
    def __init__(self):
        self.courses: Dict[str, CourseModel] = {}
        self.questions: Dict[str, QuestionModel] = {}
        self.flashcards: Dict[str, FlashcardModel] = {}
        self.sessions: Dict[str, SessionModel] = {}
        self.documents: Dict[str, DocumentModel] = {}
        self.seed()

    def seed(self):
        java = CourseModel(
            id="java",
            title="Java Programming",
            topics=[
                TopicModel(id="syntax", name="Syntax & Basics"),
                TopicModel(id="oop", name="OOP"),
                TopicModel(id="collections", name="Collections"),
            ],
        )
        self.courses[java.id] = java

        q1 = QuestionModel(
            id="q1",
            course_id="java",
            topic_id="syntax",
            type="mcq",
            stem="What is the size of int in Java?",
            options=[
                QuestionOptionModel(id="a", text="16-bit"),
                QuestionOptionModel(id="b", text="32-bit"),
                QuestionOptionModel(id="c", text="64-bit"),
                QuestionOptionModel(id="d", text="Depends on JVM"),
            ],
            answer="b",
            rationale="Java int is a 32-bit signed two's complement integer.",
            difficulty=1,
        )
        q2 = QuestionModel(
            id="q2",
            course_id="java",
            topic_id="oop",
            type="mcq",
            stem="Which keyword is used to inherit a class in Java?",
            options=[
                QuestionOptionModel(id="a", text="implements"),
                QuestionOptionModel(id="b", text="extends"),
                QuestionOptionModel(id="c", text="inherit"),
                QuestionOptionModel(id="d", text="super"),
            ],
            answer="b",
            rationale="The 'extends' keyword creates a subclass from a superclass.",
            difficulty=1,
        )
        q3 = QuestionModel(
            id="q3",
            course_id="java",
            topic_id="collections",
            type="mcq",
            stem="Which collection does not allow duplicates?",
            options=[
                QuestionOptionModel(id="a", text="ArrayList"),
                QuestionOptionModel(id="b", text="LinkedList"),
                QuestionOptionModel(id="c", text="HashSet"),
                QuestionOptionModel(id="d", text="Vector"),
            ],
            answer="c",
            rationale="Sets (e.g., HashSet) do not permit duplicate elements.",
            difficulty=1,
        )
        for q in [q1, q2, q3]:
            self.questions[q.id] = q

        f1 = FlashcardModel(
            id="f1",
            course_id="java",
            topic_id="syntax",
            front="Primitive types in Java",
            back="byte, short, int, long, float, double, boolean, char",
            due_at=time.time(),
        )
        f2 = FlashcardModel(
            id="f2",
            course_id="java",
            topic_id="oop",
            front="Polymorphism",
            back="Ability of an object to take on many forms; method overriding and overloading.",
            due_at=time.time(),
        )
        self.flashcards[f1.id] = f1
        self.flashcards[f2.id] = f2


db = InMemoryDB()

