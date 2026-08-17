from fastapi import APIRouter, Depends

from auth import require_active_user, require_admin
from schemas import CourseListResponse


router = APIRouter(
    prefix="/courses",
    tags=["Courses"],
)


@router.get(
    "",
    response_model=CourseListResponse,
)
def get_courses(
    current_user: dict = Depends(
        require_active_user
    ),
):
    return {
        "items": [
            {
                "id": 1,
                "name": "FastAPI Basic",
            },
            {
                "id": 2,
                "name": "FastAPI Security",
            },
        ]
    }


@router.delete(
    "/{course_id}",
)
def delete_course(
    course_id: int,
    current_user: dict = Depends(
        require_admin
    ),
):
    return {
        "message": (
            f"Course {course_id} has been deleted"
        ),
        "deleted_by": current_user["username"],
    }