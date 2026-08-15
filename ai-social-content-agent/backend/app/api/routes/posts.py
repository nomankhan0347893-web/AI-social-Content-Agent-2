from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.api.schemas import PostIdeaRequest, ReviewFeedbackRequest, PostResponse
from app.graph.workflow import get_workflow
from app.graph.state import PostState

router = APIRouter()

# In a production app, we would store state in a database keyed by a thread_id or post_id.
# For demonstration, we keep a simple in-memory dictionary.
mock_db = {}

from app.agents.text_agent import generate_text

@router.post("/generate", response_model=PostResponse)
async def generate_post(request: PostIdeaRequest):
    initial_state = {
        "user_idea": request.idea,
        "target_platforms": request.target_platforms,
        "uploaded_content": request.uploaded_content,
        "linkedin_format": request.linkedin_format,
        "generated_text": {},
        "text_feedback": None,
        "generated_designs": {},
        "design_feedback": None,
        "published_links": {}
    }
    
    post_id = "mock_post_123"
    
    try:
        # Run the text agent
        new_state = generate_text(initial_state)
        initial_state.update(new_state)
    except Exception as e:
        print(f"Error generating text: {e}")
        initial_state["generated_text"] = {"error": f"Failed to generate: {e}"}

    mock_db[post_id] = initial_state
    
    return PostResponse(
        status="pending_text_review",
        generated_text=initial_state.get("generated_text", {})
    )

from app.agents.design_agent import generate_design

@router.post("/{post_id}/review-text", response_model=PostResponse)
async def review_text(post_id: str, request: ReviewFeedbackRequest):
    if post_id not in mock_db:
        mock_db[post_id] = {
            "user_idea": "AI Content Automation",
            "target_platforms": ["linkedin", "twitter", "facebook", "instagram", "threads"],
            "generated_text": {
                "linkedin": "Excited to share our AI progress!",
                "twitter": "AI automation shipping fast!",
                "facebook": "Building futuristic AI tools.",
                "instagram": "Designing elegant AI workflows.",
                "threads": "AI updates coming in hot."
            },
            "template_data": {},
            "generated_designs": {}
        }
        
    state = mock_db[post_id]
    
    if request.feedback:
        # Save feedback, re-run text agent
        state["text_feedback"] = request.feedback
        from app.agents.text_agent import generate_text
        new_state = generate_text(state)
        state.update(new_state)
        return PostResponse(status="pending_text_review", generated_text=state.get("generated_text", {}))
        
    # Approve and move to design
    state["text_approved"] = True
    new_state = generate_design(state)
    state.update(new_state)
    
    return PostResponse(
        status="pending_design_review",
        generated_designs=state.get("generated_designs", {})
    )

from app.agents.publishing_agent import publish_post as do_publish

@router.post("/{post_id}/publish", response_model=PostResponse)
async def publish_post(post_id: str):
    if post_id not in mock_db:
        mock_db[post_id] = {
            "target_platforms": ["facebook", "instagram", "threads", "twitter", "linkedin"],
            "generated_text": {"facebook": "Post update"},
            "generated_designs": {}
        }
        
    state = mock_db[post_id]
    new_state = do_publish(state)
    state.update(new_state)
    
    return PostResponse(
        status="published",
        published_links=state.get("published_links", {})
    )


