from fastapi import APIRouter
from schemas.users import UserIN, UserOUT
import crud.users as users
from typing import List

router = APIRouter(
    prefix="/users",         
    tags=["Users"] 
)

@router.get("/", response_model=List[UserOUT])
async def get_users():
    return users.get_user()

@router.post("/", response_model=UserOUT)
async def add_users(user: UserIN):
    return users.add_user(user)

@router.delete("/{del_email}")
async def delete_users(del_email: str):
    return users.delete_user(del_email)