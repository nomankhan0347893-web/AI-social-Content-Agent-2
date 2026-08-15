from app.graph.state import PostState
from app.services.llm_client import get_llm
from app.core.config import settings
from langchain_core.messages import HumanMessage, SystemMessage

def generate_text(state: PostState):
    llm = get_llm()
    idea = state.get("user_idea", "")
    platforms = state.get("target_platforms", [])
    feedback = state.get("text_feedback")
    uploaded_content = state.get("uploaded_content", []) or []
    
    generated_text = state.get("generated_text", {})
    template_data = state.get("template_data", {})
    brand_name = settings.brand_kit.get("brand_name", "Our Company")
    tone = settings.brand_kit.get("tone_of_voice", "")
    platform_rules = settings.brand_kit.get("platform_rules", {})
    
    # Incorporate uploaded content into the idea if present
    full_idea = idea
    if uploaded_content:
        full_idea += f"\n\n[Note: The user also provided the following uploaded materials/context: {uploaded_content}]"
    
    base_system_prompt = (
        f"You are the social media manager for {brand_name}. "
        f"Write in our brand voice: {tone}\n"
        f"IMPORTANT GUIDELINES:\n"
        f"- Write in a captivating, human 'story-telling' format.\n"
        f"- Do NOT use ANY markdown formatting (no **bold**, no *italics*, no lists) in the post text.\n"
        f"- Do NOT use any emojis, hashtags, brackets, dashes (---, —, -), or AI-like markers.\n"
        f"- Do NOT include any conversational filler (e.g. 'Here is your post:', 'Sure!').\n"
        f"OUTPUT FORMAT: You MUST return ONLY a valid JSON object matching this exact schema:\n"
        f"{{\n"
        f"  \"post_text\": \"The raw, conversational post text...\",\n"
        f"  \"heading_text\": \"A catchy 3-5 word heading extracted from the idea\",\n"
        f"  \"brand_tagline\": \"A punchy 2-3 word tagline for {brand_name}\",\n"
        f"  \"status_label\": \"A 1-2 word status (e.g. NEW UPDATE, MILESTONE, INSIGHT)\",\n"
        f"  \"quote_text\": \"A powerful 1-sentence quote or key takeaway\",\n"
        f"  \"org_name\": \"{brand_name}\",\n"
        f"  \"org_location\": \"Global\",\n"
        f"  \"card_1_title\": \"A short stat (e.g. 10x, 24/7)\",\n"
        f"  \"card_1_desc\": \"Stat description\",\n"
        f"  \"card_2_title\": \"...\",\n"
        f"  \"card_2_desc\": \"...\",\n"
        f"  \"card_3_title\": \"...\",\n"
        f"  \"card_3_desc\": \"...\"\n"
        f"}}\n"
        f"Do NOT wrap the JSON in Markdown block ticks like ```json ... ```. Output raw JSON only.\n"
    )
    
    import json
    import re
    import time
    
    for platform in platforms:
        rule = platform_rules.get(platform, {})
        max_words = rule.get("max_words", 100)
        style = rule.get("style", "casual")
        
        prompt = base_system_prompt + (
            f"Target platform: {platform}. "
            f"Style constraint: {style}. "
            f"Maximum words: {max_words}.\n"
        )
            
        if feedback:
            prompt += f"\nPrevious feedback from reviewer (MUST INCORPORATE): {feedback}"
            
        messages = [
            SystemMessage(content=prompt),
            HumanMessage(content=full_idea)
        ]
        
        content = ""
        for attempt in range(3):
            try:
                response = llm.invoke(messages)
                content = response.content.strip()
                break
            except Exception as ex:
                print(f"Attempt {attempt + 1} failed for {platform}: {ex}")
                if attempt == 2:
                    raise ex
                time.sleep(2)
                
        content = re.sub(r'```json|```', '', content).strip()
        
        try:
            data = json.loads(content)
            clean_text = data.get("post_text", "")
            temp_data = data
        except Exception as e:
            print(f"Error parsing text_agent JSON: {e}")
            clean_text = content
            temp_data = {}
        
        # Strip out any Markdown asterisks and dashes just in case the LLM still generates them
        clean_text = clean_text.replace("**", "").replace("*", "")
        # Also remove common separators, starting dashes, or em-dashes
        clean_text = clean_text.replace("---", "").replace("—", "").replace("e—", "").replace("s—j", "")
        clean_text = clean_text.strip("-\n ")
        
        # Aggressively remove any non-alphanumeric characters at the very start of the text
        clean_text = re.sub(r'^[^a-zA-Z0-9"\'\[(]+', '', clean_text)
        
        generated_text[platform] = clean_text.strip()
        template_data[platform] = temp_data
        
        # Add a delay to prevent API Rate Limit on free tiers
        time.sleep(2)
        
    return {"generated_text": generated_text, "template_data": template_data, "text_feedback": None}
