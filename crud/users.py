import json
from schemas.users import UserIN, UserOUT
from fastapi import HTTPException

FILE_USER = "users.json"

def load_user():
    try:
        with open(FILE_USER, "r", encoding="utf-8") as f:
            data = json.load(f)
            return [UserOUT(**t) for t in data]
    except FileNotFoundError:
        return []
    
def save_user(users):
    with open(FILE_USER, "w", encoding="utf-8") as f:
        return json.dump([t.dict() for t in users], f)
    
def get_user():
    return load_user()

def add_user(user: UserIN):
    users = load_user()
    if any(u.username == user.username or u.email == user.email for u in users ):
        raise HTTPException(status_code = 400, detail = "Username або email вже використовується")
    users.append(user)
    save_user(users)
    return user

def delete_user(del_email: str):
    users = load_user()
    new_users = [u for u in users if u.email != del_email]
    if len(users) == len(new_users):
        raise HTTPException(status_code=404, detail="Користувача не знайдено")
    save_user(new_users)
    return {"massage": "Виконано."}
