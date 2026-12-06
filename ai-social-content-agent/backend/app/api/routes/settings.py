from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Dict, Any
import json
import shutil
import os
from pathlib import Path
from app.core.config import settings

router = APIRouter()
BASE_DIR = Path(__file__).resolve().parent.parent.parent / "core"
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"
try:
    os.makedirs(STATIC_DIR, exist_ok=True)
except OSError:
    STATIC_DIR = Path("/tmp/static")
    os.makedirs(STATIC_DIR, exist_ok=True)

class BrandKitUpdate(BaseModel):
    brand_name: str
    colors: Dict[str, str]
    logo_path: str
    tone_of_voice: str
    platform_rules: Dict[str, Any]

class APIKeysUpdate(BaseModel):
    mistral_api_key: str = ""
    gemini_api_key: str = ""
    twitter_api_key: str = ""
    twitter_api_secret: str = ""
    twitter_access_token: str = ""
    twitter_access_token_secret: str = ""
    linkedin_access_token: str = ""
    meta_app_id: str = ""
    meta_page_access_token: str = ""
    slack_webhook_url: str = ""

@router.get("/brand")
async def get_brand_kit():
    return settings.brand_kit

@router.post("/brand")
async def update_brand_kit(new_kit: BrandKitUpdate):
    try:
        updated_kit = new_kit.dict()
        with open(BASE_DIR / "brand_kit.json", "w", encoding="utf-8") as f:
            json.dump(updated_kit, f, indent=2)
        settings.brand_kit = updated_kit
        return {"status": "success", "message": "Brand kit updated"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/keys")
async def get_api_keys():
    return {
        "mistral_api_key": settings.mistral_api_key,
        "gemini_api_key": settings.gemini_api_key,
        "twitter_api_key": settings.twitter_api_key,
        "twitter_api_secret": settings.twitter_api_secret,
        "twitter_access_token": settings.twitter_access_token,
        "twitter_access_token_secret": settings.twitter_access_token_secret,
        "linkedin_access_token": settings.linkedin_access_token,
        "meta_app_id": settings.meta_app_id,
        "meta_page_access_token": settings.meta_page_access_token,
        "slack_webhook_url": settings.slack_webhook_url
    }

@router.post("/keys")
async def update_api_keys(keys: APIKeysUpdate):
    try:
        settings.mistral_api_key = keys.mistral_api_key
        if keys.gemini_api_key:
            settings.gemini_api_key = keys.gemini_api_key
        settings.twitter_api_key = keys.twitter_api_key
        settings.twitter_api_secret = keys.twitter_api_secret
        settings.twitter_access_token = keys.twitter_access_token
        settings.twitter_access_token_secret = keys.twitter_access_token_secret
        settings.linkedin_access_token = keys.linkedin_access_token
        settings.meta_app_id = keys.meta_app_id
        settings.meta_page_access_token = keys.meta_page_access_token
        settings.slack_webhook_url = keys.slack_webhook_url
        
        env_path = BASE_DIR.parent.parent / ".env"
        env_content = f"""MISTRAL_API_KEY="{keys.mistral_api_key}"
GEMINI_API_KEY="{settings.gemini_api_key}"
TWITTER_API_KEY="{keys.twitter_api_key}"
TWITTER_API_SECRET="{keys.twitter_api_secret}"
TWITTER_ACCESS_TOKEN="{keys.twitter_access_token}"
TWITTER_ACCESS_TOKEN_SECRET="{keys.twitter_access_token_secret}"
LINKEDIN_ACCESS_TOKEN="{keys.linkedin_access_token}"
META_APP_ID="{keys.meta_app_id}"
META_PAGE_ACCESS_TOKEN="{keys.meta_page_access_token}"
SLACK_WEBHOOK_URL="{keys.slack_webhook_url}"
"""
        with open(env_path, "w", encoding="utf-8") as f:
            f.write(env_content)
            
        return {"status": "success", "message": "API keys saved to .env"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/brand/logo")
async def upload_logo(file: UploadFile = File(...)):
    try:
        logo_path = STATIC_DIR / "logo.png"
        with open(logo_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Update config path
        settings.brand_kit["logo_path"] = "app/static/logo.png"
        with open(BASE_DIR / "brand_kit.json", "w", encoding="utf-8") as f:
            json.dump(settings.brand_kit, f, indent=2)
            
        return {"status": "success", "logo_path": "app/static/logo.png"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
