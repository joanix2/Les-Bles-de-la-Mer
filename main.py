from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Les Blés de la Mer")

STATIC_DIR = Path(__file__).resolve().parent

app.mount("/images", StaticFiles(directory=STATIC_DIR / "images"), name="images")


@app.get("/")
async def index():
    return FileResponse(STATIC_DIR / "lesblesdlamer_v3.html")


@app.get("/{filename}")
async def static_files(filename: str):
    file_path = STATIC_DIR / filename
    if file_path.is_file() and file_path.suffix in {".css", ".js", ".html"}:
        return FileResponse(file_path)
    return {"detail": "Not found"}
