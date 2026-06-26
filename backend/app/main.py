from fastapi import FastAPI
from app.core.config import settings
from app.api.routes.chat import router as chat_router

app = FastAPI(
    title = settings.APP_NAME,
    version = settings.APP_VERSION,
)

app.include_router(chat_router, prefix="/api/v1/chat", tags=["chat"])

@app.get("/")
def health_check():
    return {
        "message": "Cashback Rewards Platform Running",
        "environment": settings.ENVIRONMENT,
    }
    
