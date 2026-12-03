import os
import json
from pathlib import Path
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    mistral_api_key: str = ""
    gemini_api_key: str = ""
    twitter_api_key: str = ""
    twitter_api_secret: str = ""
    twitter_access_token: str = ""
    twitter_access_token_secret: str = ""
    twitter_refresh_token: str = ""
    linkedin_access_token: str = ""
    meta_app_id: str = ""
    meta_page_access_token: str = ""
    threads_access_token: str = ""
    threads_user_id: str = ""
    public_base_url: str = ""
    slack_webhook_url: str = ""
    resend_api_key: str = ""
    
    brand_kit: dict = {}

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()

# Load brand kit
BASE_DIR = Path(__file__).resolve().parent
with open(BASE_DIR / "brand_kit.json", "r", encoding="utf-8") as f:
    settings.brand_kit = json.load(f)
