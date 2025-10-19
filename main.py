from fastapi import FastAPI
from routers import tasks, users

app = FastAPI()

# Підключаємо router
app.include_router(tasks.router)
app.include_router(users.router)