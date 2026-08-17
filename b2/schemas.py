from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str


class Course(BaseModel):
    id: int
    name: str


class CourseListResponse(BaseModel):
    items: list[Course]