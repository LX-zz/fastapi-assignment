from fastapi import APIRouter
from app.models.user import UserCreate, UserResponse

router = APIRouter(tags=["users"])

@router.post("/create_user", response_model=UserResponse)
async def create_user(user: UserCreate):
    return user.model_dump()
