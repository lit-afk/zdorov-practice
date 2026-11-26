from fastapi import FastAPI
from app.database import engine, Base

# Обязательно импортируем модели, чтобы SQLAlchemy знала о них
from app.users import models as user_models
from app.tasks import models as task_models
from app.auth import models as auth_models

from app.users.router import router as users_router
from app.auth.router import router as auth_router
from app.tasks.router import router as tasks_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API")

app.include_router(users_router)
app.include_router(auth_router)
app.include_router(tasks_router)

@app.get("/api/health", tags=["Health"])
def health_check():
    return {"status": "ok", "message": "Каркас работает"}