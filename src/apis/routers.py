from fastapi import FastAPI

from src.apis.features.chat.router import router as chat_router


def include_api_routers(app: FastAPI) -> None:
    app.include_router(chat_router)
