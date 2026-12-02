from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from src.apis.routers import include_api_routers
from src.paths import PROJECT_ROOT
from src.constants import PROJECT_NAME

WEB_DIR = PROJECT_ROOT / "web"


def create_app() -> FastAPI:
    app = FastAPI(title=PROJECT_NAME, docs_url="/docs")

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    include_api_routers(app)

    @app.get("/", include_in_schema=False)
    async def index() -> FileResponse:
        return FileResponse(WEB_DIR / "index.html")

    app.mount("/static", StaticFiles(directory=WEB_DIR), name="static")
    return app
