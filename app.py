"""本地预览首页：uvicorn app:app --host 0.0.0.0 --port 8000"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI(openapi_url=None)
INDEX = Path(__file__).with_name("index.html")


@app.api_route("/", methods=["GET", "HEAD"])
@app.api_route("/index.html", methods=["GET", "HEAD"])
async def homepage() -> FileResponse:
    return FileResponse(INDEX, headers={"Cache-Control": "no-store"})
