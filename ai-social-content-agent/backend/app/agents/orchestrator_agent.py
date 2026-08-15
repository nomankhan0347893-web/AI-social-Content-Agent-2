from app.graph.state import PostState
from app.services.llm_client import get_llm
from app.core.config import settings
from langchain_core.messages import HumanMessage, SystemMessage

def check_text(state: PostState):
    generated_text = state.get("generated_text", {})
    if not generated_text:
        return {"text_approved": False, "text_feedback": "No text was generated. Please generate the text."}
        
    llm = get_llm()
    tone_of_voice = settings.brand_kit.get("tone_of_voice", "")
    platform_rules = settings.brand_kit.get("platform_rules", {})
    
    rules_text = "\n".join([f"- {plat.upper()}: {rule.get('style', '')} (Max {rule.get('max_words', 100)} words)" for plat, rule in platform_rules.items()])
    
    system_prompt = (
        "You are the Orchestrator Agent. Your job is to review social media posts "
        "and ensure they strictly follow the brand's tone of voice and platform rules.\n"
        f"Brand Tone: {tone_of_voice}\n"
        f"Platform Rules:\n{rules_text}\n\n"
        "Instructions: Reply ONLY with 'APPROVED' if the text perfectly matches the brand tone and rules. "
        "If it violates the tone (e.g., uses buzzwords like 'game-changer', is too long, or is promotional), reply with "
        "'REJECTED: ' followed by a brief, clear explanation of what is wrong and how to fix it."
    )
    
    # We will evaluate all texts together. If any fails, we reject.
    combined_text = "\n\n".join([f"Platform ({plat}): {text}" for plat, text in generated_text.items()])
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=f"Please review these posts:\n\n{combined_text}")
    ]
    
    response = llm.invoke(messages).content.strip()
    
    if response.startswith("APPROVED"):
        return {"text_approved": True, "text_feedback": None}
    else:
        feedback = response.replace("REJECTED:", "").strip()
        return {"text_approved": False, "text_feedback": feedback}

def check_design(state: PostState):
    generated_designs = state.get("generated_designs", {})
    
    if not generated_designs:
        return {"design_approved": False, "design_feedback": "No designs generated. Please try again."}
        
    return {"design_approved": True, "design_feedback": None}
