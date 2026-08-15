from app.graph.state import PostState
from app.services.platforms.twitter_client import post_to_twitter
from app.services.platforms.linkedin_client import post_to_linkedin
from app.services.platforms.meta_client import post_to_meta

def publish_post(state: PostState):
    generated_text = state.get("generated_text", {})
    generated_designs = state.get("generated_designs", {})
    target_platforms = state.get("target_platforms", [])
    
    published_links = {}
    
    for platform in target_platforms:
        text = generated_text.get(platform, "")
        image_path = generated_designs.get(platform)
        
        try:
            # Per requirement: post ONLY text to Twitter and Threads
            if platform == "twitter":
                link = post_to_twitter(text, image_path=None)
            elif platform == "threads":
                link = post_to_meta(text, image_path=None, platform="threads")
            elif platform == "linkedin":
                link = post_to_linkedin(text, image_path)
            elif platform in ["facebook", "instagram"]:
                link = post_to_meta(text, image_path, platform=platform)
            else:
                link = f"Unsupported platform: {platform}"
                
            published_links[platform] = link
        except Exception as e:
            print(f"Failed to publish to {platform}: {e}")
            published_links[platform] = f"Error: {e}"
            
    return {"published_links": published_links}
