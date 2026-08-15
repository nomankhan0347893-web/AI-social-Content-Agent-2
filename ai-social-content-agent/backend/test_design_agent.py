import sys
sys.path.insert(0, '.')

from app.agents.design_agent import generate_design

state = {
    "generated_text": {"twitter": "test text"},
    "uploaded_content": []
}

try:
    print(generate_design(state))
except Exception as e:
    import traceback
    traceback.print_exc()
