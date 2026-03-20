from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import ValidationError
from app.config import settings
from app.routes import users, products, auth, headers_routes

app = FastAPI(
    title=settings.app_name,
    version=settings.api_version,
    debug=settings.debug
)

app.include_router(users.router)
app.include_router(products.router)
app.include_router(auth.router)
app.include_router(headers_routes.router)

@app.exception_handler(ValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={"message": "Ошибка валидации", "details": exc.errors()}
    )

@app.get("/")
async def root():
    return {
        "message": f"Добро пожаловать в {settings.app_name}",
        "version": settings.api_version,
        "documentation": "/docs"
    }
