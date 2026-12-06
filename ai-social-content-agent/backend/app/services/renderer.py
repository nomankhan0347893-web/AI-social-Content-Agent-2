import os
import subprocess
import tempfile
import sys
from pathlib import Path

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
DESIGNS_DIR = STATIC_DIR / "designs"
try:
    os.makedirs(DESIGNS_DIR, exist_ok=True)
except OSError:
    DESIGNS_DIR = Path("/tmp/static/designs")
    os.makedirs(DESIGNS_DIR, exist_ok=True)

WORKER_SCRIPT = Path(__file__).resolve().parent / "playwright_worker.py"

def render_html_to_image(html_content: str, filename: str, width: int = 1080, height: int = 1080) -> str:
    """
    Renders HTML content to an image using Playwright (msedge).
    Runs in a completely isolated subprocess to prevent Playwright's asyncio loop 
    from crashing the FastAPI Uvicorn server on Windows.
    """
    filepath = DESIGNS_DIR / filename
    
    # Save the HTML to a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".html", mode="w", encoding="utf-8") as f:
        f.write(html_content)
        temp_html_path = f.name
        
    try:
        # Call the worker script in a separate process
        subprocess.run(
            [sys.executable, str(WORKER_SCRIPT), temp_html_path, str(filepath), str(width), str(height)],
            check=True,
            capture_output=True,
            text=True
        )
    except subprocess.CalledProcessError as e:
        print(f"Playwright Worker Error:\nSTDOUT: {e.stdout}\nSTDERR: {e.stderr}")
        raise
    finally:
        # Cleanup temp file
        if os.path.exists(temp_html_path):
            os.remove(temp_html_path)
        
    return f"http://127.0.0.1:8000/static/designs/{filename}"

def render_html_to_pdf(html_content: str, filename: str, width: int = 1080, height: int = 1080) -> str:
    """
    Renders HTML content to a PDF document. Ideal for LinkedIn Carousels.
    """
    filepath = DESIGNS_DIR / filename
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".html", mode="w", encoding="utf-8") as f:
        f.write(html_content)
        temp_html_path = f.name
        
    try:
        subprocess.run(
            [sys.executable, str(WORKER_SCRIPT), temp_html_path, str(filepath), str(width), str(height)],
            check=True,
            capture_output=True,
            text=True
        )
    except subprocess.CalledProcessError as e:
        print(f"Playwright Worker Error:\nSTDOUT: {e.stdout}\nSTDERR: {e.stderr}")
        raise
    finally:
        if os.path.exists(temp_html_path):
            os.remove(temp_html_path)
        
    return f"http://127.0.0.1:8000/static/designs/{filename}"
