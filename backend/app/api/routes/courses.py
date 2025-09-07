from fastapi import APIRouter, Depends
from ...services.course_service import CourseService
from ...deps import get_course_service

router = APIRouter(tags=["courses"])


@router.get("/courses")
def list_courses(svc: CourseService = Depends(get_course_service)):
    return svc.list_courses()


@router.get("/courses/{course_id}")
def get_course(course_id: str, svc: CourseService = Depends(get_course_service)):
    return svc.get_course(course_id)


@router.get("/courses/{course_id}/topics")
def list_topics(course_id: str, svc: CourseService = Depends(get_course_service)):
    return svc.list_topics(course_id)

