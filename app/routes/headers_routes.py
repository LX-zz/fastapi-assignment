from fastapi import APIRouter, Depends, Response
from datetime import datetime
from app.models.headers import CommonHeaders

router = APIRouter(tags=["headers"])

@router.get("/headers")
async def get_headers(headers: CommonHeaders = Depends()):
    return {
        "User-Agent": headers.user_agent,
        "Accept-Language": headers.accept_language
    }

@router.get("/info")
async def get_info(headers: CommonHeaders = Depends(), response: Response = None):
    current_time = datetime.now().isoformat()
    response.headers["X-Server-Time"] = current_time
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": headers.user_agent,
            "Accept-Language": headers.accept_language
        }
    }
