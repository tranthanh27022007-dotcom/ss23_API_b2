from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from middleware import system_header_middleware
from routers import courses, health


app = FastAPI(
    title="Learning Management System",
    version="1.0.0",
)

ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=[
        "GET",
        "DELETE",
        "OPTIONS",
    ],
    allow_headers=[
        "Authorization",
        "Content-Type",
    ],
)


app.middleware("http")(
    system_header_middleware
)


app.include_router(
    health.router
)

app.include_router(
    courses.router
)


@app.get("/")
def root():
    return {
        "message": "Learning Management System API"
    }