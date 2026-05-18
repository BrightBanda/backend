from fastapi import APIRouter
from app.schemas.user import UserCreate

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
def register(user: UserCreate):
    return {"message": "User registered successfully", "user": user}
