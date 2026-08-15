import os
from pathlib import Path

layouts_dir = Path("E:/AI social Content Agent 2/ai-social-content-agent/backend/app/templates/layouts")

unified_html = """<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;500;600;700&display=swap');

    * { box-sizing: border-box; }

    body {
        /* Restored blackish light dark radial gradient */
        background: radial-gradient(circle at 30% 20%, {{secondary_color}} 0%, #0d0d12 70%);
        font-family: 'Inter', 'Helvetica Neue', Arial, sans-serif;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        min-height: 100vh;
        margin: 0;
        padding: 40px;
    }

    .card {
        position: relative;
        /* Stretched left to right for clearer text */
        max-width: 900px;
        width: 100%;
        background: #ffffff;
        color: #1c1c1f;
        padding: 56px 60px 50px;
        border-radius: 20px;
        box-shadow: 0 20px 60px -10px rgba(0,0,0,0.1);
        overflow: hidden;
        text-align: center;
        border: 1px solid rgba(0,0,0,0.05);
    }

    .logo-wrap {
        display: {{logo_display}};
        justify-content: center;
        margin-bottom: 24px;
    }
    .logo-wrap img {
        max-height: 60px;
        max-width: 260px;
        border-radius: 8px;
        object-fit: contain;
    }

    .eyebrow {
        font-size: 0.8rem;
        letter-spacing: 3px;
        text-transform: uppercase;
        font-weight: 600;
        color: #64748b;
        margin-bottom: 10px;
    }

    h1 {
        font-family: 'Playfair Display', 'Helvetica Neue', serif;
        font-size: 2.2rem;
        font-weight: 700;
        line-height: 1.2;
        margin: 0 0 24px;
        color: #0f172a;
        letter-spacing: -0.3px;
    }

    p.body-text {
        font-size: 1.4rem;
        line-height: 1.6;
        white-space: pre-wrap;
        color: #334155;
        margin: 0 auto;
        max-width: 800px;
        font-weight: 400;
    }

    .uploaded-image {
        display: {{image_display}};
        max-width: 100%;
        max-height: 380px;
        border-radius: 12px;
        margin-top: 32px;
        box-shadow: 0 10px 30px -10px rgba(0,0,0,0.15);
        object-fit: cover;
    }

    .footer {
        margin-top: 40px;
        padding-top: 24px;
        border-top: 1px solid #e2e8f0;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 12px;
        font-weight: 600;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        font-size: 0.75rem;
        color: #94a3b8;
    }
</style>
</head>
<body>
    <div class="card">
        <div class="logo-wrap">
            <img src="{{logo_src}}" alt="logo">
        </div>
        
        <div class="eyebrow">{{brand_name}}</div>
        
        <p class="body-text">{{text}}</p>

        <img class="uploaded-image" src="{{uploaded_image_src}}" />

        <div class="footer">Professional Update</div>
    </div>
    
    <script>
        function fitText() {
            const card = document.querySelector('.card');
            const text = document.querySelector('.body-text');
            if (!card || !text) return;
            
            let fontSize = parseFloat(window.getComputedStyle(text).fontSize);
            // Shrink font size until the card fits in the viewport
            while (card.scrollHeight > window.innerHeight - 80 && fontSize > 12) {
                fontSize -= 0.5;
                text.style.fontSize = fontSize + 'px';
            }
        }
        // Run immediately after load
        window.onload = fitText;
    </script>
</body>
</html>
"""

platforms = ["default.html", "facebook.html", "instagram.html", "linkedin.html", "twitter.html"]

for p in platforms:
    filepath = layouts_dir / p
    filepath.write_text(unified_html, encoding="utf-8")
    print(f"Updated {p}")
