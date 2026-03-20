from fastapi import HTTPException, Response, Request
from app.database.mock_db import valid_users, sessions, get_user_id_from_username
from app.utils.security import create_session_token, verify_session_token
from app.config import settings
import time

class AuthService:
    @staticmethod
    def authenticate(username: str, password: str):
        if username not in valid_users or valid_users[username] != password:
            raise HTTPException(status_code=401, detail="Неверные учетные данные")
        return get_user_id_from_username(username)
    
    @staticmethod
    def create_session(user_id: str, response: Response, username: str = None):
        timestamp = int(time.time())
        session_token = create_session_token(user_id, timestamp)
        sessions[user_id] = {"username": username or user_id, "last_activity": timestamp}
        response.set_cookie(
            key="session_token",
            value=session_token,
            httponly=True,
            max_age=settings.session_max_age,
            secure=False,
            samesite="lax"
        )
        return session_token
    
    @staticmethod
    def verify_and_update_session(request: Request, response: Response):
        session_token = request.cookies.get("session_token")
        if not session_token:
            return None
        session_data = verify_session_token(session_token)
        if not session_data:
            return None
        user_id = session_data["user_id"]
        time_diff = session_data["time_diff"]
        if user_id not in sessions:
            return None
        if time_diff >= 180:
            new_timestamp = int(time.time())
            new_session_token = create_session_token(user_id, new_timestamp)
            sessions[user_id]["last_activity"] = new_timestamp
            response.set_cookie(
                key="session_token",
                value=new_session_token,
                httponly=True,
                max_age=settings.session_max_age,
                secure=False,
                samesite="lax"
            )
        return {
            "user_id": user_id,
            "username": sessions[user_id]["username"],
            "profile": {
                "name": sessions[user_id]["username"],
                "email": f"{sessions[user_id]['username']}@example.com"
            }
        }
