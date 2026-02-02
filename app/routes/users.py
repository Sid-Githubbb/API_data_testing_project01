# app/routes/users.py
from fastapi import APIRouter, HTTPException
from app.data.in_memory_store import USERS_DB
from app.models.user_models import UserResponse

router = APIRouter()

@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    if user_id <= 0:
        raise HTTPException(status_code=400, detail="Enter positive integer")
    if user_id not in USERS_DB:
        raise HTTPException(status_code=404, detail="User not found")


    return USERS_DB[user_id]


#This endpoint is the data producer.