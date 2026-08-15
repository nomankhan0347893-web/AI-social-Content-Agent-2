from pydantic import BaseModel
from typing import List, Optional, Dict

class PostIdeaRequest(BaseModel):
    idea: str
    target_platforms: List[str]
    # For simplicity, uploaded_content could just be URLs or base64. 
    # In a real app with file uploads, you'd use UploadFile in FastAPI routes.
    uploaded_content: Optional[List[str]] = []
    linkedin_format: Optional[str] = "image"  # 'image' or 'carousel'

class ReviewFeedbackRequest(BaseModel):
    feedback: str

class PostResponse(BaseModel):
    status: str
    generated_text: Optional[Dict[str, str]] = None
    generated_designs: Optional[Dict[str, str]] = None
    published_links: Optional[Dict[str, str]] = None
