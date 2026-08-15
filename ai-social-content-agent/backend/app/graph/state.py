from typing import TypedDict, Annotated, List, Dict, Optional
import operator
from langchain_core.messages import BaseMessage

class PostState(TypedDict):
    # Inputs
    user_idea: Optional[str]
    uploaded_content: Optional[List[str]]
    target_platforms: List[str]
    linkedin_format: Optional[str]
    is_uploaded_path: bool
    
    # Text Generation Phase
    generated_text: Dict[str, str]
    template_data: Dict[str, dict]
    text_feedback: Optional[str]
    text_approved: bool
    
    # Design Generation Phase
    generated_designs: Dict[str, str]
    design_feedback: Optional[str]
    design_approved: bool
    
    # Publishing Phase
    published_links: Dict[str, str]
    
    # LangGraph message history
    messages: Annotated[List[BaseMessage], operator.add]
