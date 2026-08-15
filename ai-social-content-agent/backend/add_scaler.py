import os
from pathlib import Path

layouts_dir = Path("E:/AI social Content Agent 2/ai-social-content-agent/backend/app/templates/layouts")

script_tag = """
<script>
    function fitText() {
        const card = document.querySelector('.card');
        const text = document.querySelector('.body-text');
        if (!card || !text) return;
        
        let fontSize = parseFloat(window.getComputedStyle(text).fontSize);
        // Shrink font size until the card fits in the viewport
        while (card.scrollHeight > window.innerHeight - 80 && fontSize > 10) {
            fontSize -= 0.5;
            text.style.fontSize = fontSize + 'px';
        }
    }
    window.onload = fitText;
</script>
"""

for file in layouts_dir.glob("*.html"):
    content = file.read_text(encoding="utf-8")
    if "<script>" not in content and "</body>" in content:
        content = content.replace("</body>", f"{script_tag}\n</body>")
        file.write_text(content, encoding="utf-8")
        print(f"Added auto-scale script to {file.name}")
