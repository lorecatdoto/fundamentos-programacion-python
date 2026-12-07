from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.errors import LessonNotFoundError
from app.routers import health, lessons, progress

app = FastAPI(title="Fundamentos API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_methods=["GET", "PUT", "DELETE"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(lessons.router)
app.include_router(progress.router)

@app.exception_handler(LessonNotFoundError)
async def lesson_not_found_handler(request: Request, exc: LessonNotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})

