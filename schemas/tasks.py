from pydantic import BaseModel, EmailStr


class Task(BaseModel):
    id: int
    title: str
    desc: str
    deadline: str
    priority: str
    done: bool = False

