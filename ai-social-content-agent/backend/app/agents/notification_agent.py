from app.graph.state import PostState
from app.services.notifier import send_notification

def notify_user(state: PostState):
    published_links = state.get("published_links", {})
    
    if published_links:
        message = "Your social media posts are live!\n"
        for platform, link in published_links.items():
            message += f"- {platform.capitalize()}: {link}\n"
    else:
        message = "Workflow finished, but no posts were published."
        
    send_notification(message)
    
    # We could also notify during the review phases in a fully async system.
    return state
