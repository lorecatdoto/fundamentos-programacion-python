from fastapi import FastAPI

from app.routers import health

app = FastAPI(title="Fundamentos API")
app.include_router(health.router)