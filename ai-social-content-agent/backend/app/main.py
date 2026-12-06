from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.api.routes import posts, settings
import os
from pathlib import Path

app = FastAPI(title="Devsil AI Social Agent")

STATIC_DIR = Path(__file__).resolve().parent / "static"
try:
    os.makedirs(STATIC_DIR, exist_ok=True)
except OSError:
    STATIC_DIR = Path("/tmp/static")
    os.makedirs(STATIC_DIR, exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

from fastapi.responses import FileResponse

@app.get("/static/designs/{filename}")
async def serve_design_image(filename: str):
    file_path = STATIC_DIR / "designs" / filename
    if not file_path.exists():
        return {"error": "File not found"}
    ext = filename.split(".")[-1].lower()
    media_type = "image/jpeg" if ext in ["jpg", "jpeg"] else "image/png"
    headers = {
        "ngrok-skip-browser-warning": "69420",
        "Access-Control-Allow-Origin": "*",
        "Content-Type": media_type
    }
    return FileResponse(file_path, media_type=media_type, headers=headers)

app.include_router(posts.router, prefix="/api/posts", tags=["posts"])
app.include_router(settings.router, prefix="/api/settings", tags=["settings"])

@app.get("/")
def read_root():
    return {"message": "Devsil AI Social Content Agent API"}
