from langgraph.graph import StateGraph, END
from app.graph.state import PostState

# Import agent functions (these will be defined in their respective files)
from app.agents.text_agent import generate_text
from app.agents.design_agent import generate_design
from app.agents.orchestrator_agent import check_text, check_design
from app.agents.publishing_agent import publish_post
from app.agents.notification_agent import notify_user

def route_initial(state: PostState):
    if state.get("is_uploaded_path"):
        return "publish_post"
    return "generate_text"

def route_text_review(state: PostState):
    if state.get("text_approved"):
        return "generate_design"
    return "generate_text"

def route_design_review(state: PostState):
    if state.get("design_approved"):
        return "publish_post"
    return "generate_design"

# Initialize graph
workflow = StateGraph(PostState)

# Add nodes
workflow.add_node("generate_text", generate_text)
workflow.add_node("check_text", check_text)
workflow.add_node("generate_design", generate_design)
workflow.add_node("check_design", check_design)
workflow.add_node("publish_post", publish_post)
workflow.add_node("notify_user", notify_user)

# Add edges
workflow.set_conditional_entry_point(
    route_initial,
    {
        "publish_post": "publish_post",
        "generate_text": "generate_text"
    }
)

workflow.add_edge("generate_text", "check_text")
workflow.add_conditional_edges(
    "check_text",
    route_text_review,
    {
        "generate_design": "generate_design",
        "generate_text": "generate_text"
    }
)

workflow.add_edge("generate_design", "check_design")
workflow.add_conditional_edges(
    "check_design",
    route_design_review,
    {
        "publish_post": "publish_post",
        "generate_design": "generate_design"
    }
)

workflow.add_edge("publish_post", "notify_user")
workflow.add_edge("notify_user", END)

app_graph = workflow.compile()

def get_workflow():
    return app_graph

