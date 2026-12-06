import base64
import io
import os
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
DESIGNS_DIR = STATIC_DIR / "designs"
try:
    os.makedirs(DESIGNS_DIR, exist_ok=True)
except OSError:
    DESIGNS_DIR = Path("/tmp/static/designs")
    os.makedirs(DESIGNS_DIR, exist_ok=True)

WORKER_SCRIPT = Path(__file__).resolve().parent / "playwright_worker.py"


def _hex_to_rgb(hex_color: str, default=(11, 14, 20)):
    try:
        h = hex_color.lstrip("#")
        if len(h) == 6:
            return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))
    except Exception:
        pass
    return default


def _load_font(size: int):
    for candidate in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ):
        if os.path.exists(candidate):
            try:
                return ImageFont.truetype(candidate, size=size)
            except Exception:
                pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def render_fallback_png_data_url(width: int = 1080, height: int = 1080, meta: dict = None) -> str:
    """Render a clean branded PNG card with Pillow and return it as a base64 data URL."""
    meta = meta or {}
    bg_rgb = _hex_to_rgb(meta.get("secondary_color", "#0b0e14"), (11, 14, 20))
    accent_rgb = _hex_to_rgb(meta.get("accent_color", "#E1306C"), (225, 48, 108))
    text_rgb = _hex_to_rgb(meta.get("primary_color", "#ffffff"), (255, 255, 255))

    img = Image.new("RGB", (width, height), bg_rgb)
    draw = ImageDraw.Draw(img)

    # Top accent bar and subtle glass card
    draw.rectangle([0, 0, width, 14], fill=accent_rgb)
    pad = int(width * 0.07)
    card_top = int(height * 0.16)
    card_bottom = height - pad
    card_bg = tuple(min(255, c + 14) for c in bg_rgb)
    draw.rounded_rectangle([pad, card_top, width - pad, card_bottom], radius=28, fill=card_bg, outline=accent_rgb, width=3)

    brand_font = _load_font(34)
    sub_font = _load_font(22)
    head_font = _load_font(48)
    body_font = _load_font(28)

    brand_name = meta.get("brand_name", "Devsil")
    platform = (meta.get("platform") or "SOCIAL").upper()
    heading = meta.get("heading_text", "Latest Update")
    body = meta.get("body_text", "")

    draw.text((pad, int(height * 0.06)), brand_name, fill=text_rgb, font=brand_font)
    draw.text((width - pad - 220, int(height * 0.065)), platform, fill=accent_rgb, font=sub_font)

    y = card_top + 48
    max_head_chars = max(20, int((width - 2 * pad - 80) / 26))
    for line in textwrap.wrap(heading, width=max_head_chars)[:3]:
        draw.text((pad + 40, y), line, fill=text_rgb, font=head_font)
        y += 62

    y += 28
    max_body_chars = max(30, int((width - 2 * pad - 80) / 15))
    muted_rgb = tuple(max(160, c - 40) for c in text_rgb)
    for line in textwrap.wrap(body, width=max_body_chars)[:14]:
        if y > card_bottom - 60:
            break
        draw.text((pad + 40, y), line, fill=muted_rgb, font=body_font)
        y += 40

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("utf-8")
    return f"data:image/png;base64,{b64}"


def render_html_to_image(html_content: str, filename: str, width: int = 1080, height: int = 1080, meta: dict = None) -> str:
    """
    Renders HTML content to an image using Playwright locally, or a Pillow-rendered
    base64 PNG fallback on serverless environments (e.g. Vercel) where Chromium is unavailable.
    """
    if os.environ.get("VERCEL"):
        return render_fallback_png_data_url(width=width, height=height, meta=meta)

    filepath = DESIGNS_DIR / filename

    with tempfile.NamedTemporaryFile(delete=False, suffix=".html", mode="w", encoding="utf-8") as f:
        f.write(html_content)
        temp_html_path = f.name

    try:
        subprocess.run(
            [sys.executable, str(WORKER_SCRIPT), temp_html_path, str(filepath), str(width), str(height)],
            check=True,
            capture_output=True,
            text=True,
        )
        return f"http://127.0.0.1:8000/static/designs/{filename}"
    except Exception as e:
        print(f"Playwright Worker Fallback ({filename}): {e}")
        return render_fallback_png_data_url(width=width, height=height, meta=meta)
    finally:
        if os.path.exists(temp_html_path):
            os.remove(temp_html_path)


def render_html_to_pdf(html_content: str, filename: str, width: int = 1080, height: int = 1080, meta: dict = None) -> str:
    """
    Renders HTML content to a PDF document locally, or falls back to a PNG data URL on Vercel.
    """
    if os.environ.get("VERCEL"):
        return render_fallback_png_data_url(width=width, height=height, meta=meta)

    filepath = DESIGNS_DIR / filename

    with tempfile.NamedTemporaryFile(delete=False, suffix=".html", mode="w", encoding="utf-8") as f:
        f.write(html_content)
        temp_html_path = f.name

    try:
        subprocess.run(
            [sys.executable, str(WORKER_SCRIPT), temp_html_path, str(filepath), str(width), str(height)],
            check=True,
            capture_output=True,
            text=True,
        )
        return f"http://127.0.0.1:8000/static/designs/{filename}"
    except Exception as e:
        print(f"Playwright PDF Worker Fallback ({filename}): {e}")
        return render_fallback_png_data_url(width=width, height=height, meta=meta)
    finally:
        if os.path.exists(temp_html_path):
            os.remove(temp_html_path)
