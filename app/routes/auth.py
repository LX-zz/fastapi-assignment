from fastapi import APIRouter, HTTPException, Response, Request
from pydantic import BaseModel
from app.services.auth_service import AuthService

router = APIRouter(tags=["authentication"])

class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
async def login(login_data: LoginRequest, response: Response):
    user_id = AuthService.authenticate(login_data.username, login_data.password)
    AuthService.create_session(user_id, response, login_data.username)
    return {"message": "Вход выполнен успешно"}

@router.get("/user")
async def get_user_profile(request: Request, response: Response):
    user_data = AuthService.verify_and_update_session(request, response)
    if not user_data:
        raise HTTPException(status_code=401, detail={"message": "Неавторизованный доступ"})
    return user_data

@router.get("/profile")
async def get_profile(request: Request, response: Response):
    return await get_user_profile(request, response)
