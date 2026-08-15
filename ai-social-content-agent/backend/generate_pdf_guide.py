import markdown
import asyncio
from pathlib import Path
from app.services.playwright_worker import main

def build_pdf():
    # Read Markdown content from workspace
    md_path = Path("E:/AI social Content Agent 2/ai-social-content-agent/learning_general.md")
    md_content = md_path.read_text(encoding="utf-8")
    
    # Convert Markdown to HTML
    html_text = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
    
    # Wrap in beautifully styled Glassmorphism Dark Theme HTML
    full_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
  body {{
    font-family: 'Inter', sans-serif;
    padding: 50px;
    background: #0b0f19;
    color: #e2e8f0;
    line-height: 1.7;
  }}
  h1 {{
    font-size: 2.5rem;
    font-weight: 800;
    color: #38bdf8;
    margin-bottom: 1.5rem;
    border-bottom: 3px solid #1e293b;
    padding-bottom: 0.75rem;
  }}
  h2 {{
    font-size: 1.8rem;
    font-weight: 700;
    color: #34d399;
    margin-top: 2.5rem;
    margin-bottom: 1rem;
    border-bottom: 1px solid #1e293b;
    padding-bottom: 0.5rem;
  }}
  h3 {{
    font-size: 1.3rem;
    font-weight: 600;
    color: #fbbf24;
    margin-top: 1.75rem;
    margin-bottom: 0.75rem;
  }}
  p {{
    margin-bottom: 1rem;
    font-size: 1.05rem;
    color: #cbd5e1;
  }}
  code {{
    background: #1e293b;
    color: #38bdf8;
    padding: 0.25rem 0.5rem;
    border-radius: 0.375rem;
    font-size: 0.95rem;
    font-family: monospace;
  }}
  pre {{
    background: #0f172a;
    padding: 1.25rem;
    border-radius: 0.75rem;
    overflow-x: auto;
    border: 1px solid #1e293b;
    margin-top: 1rem;
    margin-bottom: 1.5rem;
  }}
  pre code {{
    background: transparent;
    padding: 0;
    color: #f1f5f9;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 1.5rem;
    margin-bottom: 1.5rem;
  }}
  th, td {{
    border: 1px solid #1e293b;
    padding: 0.85rem;
    text-align: left;
  }}
  th {{
    background: #1e293b;
    color: #38bdf8;
    font-weight: 600;
  }}
  td {{
    background: rgba(255, 255, 255, 0.02);
  }}
  blockquote {{
    border-left: 4px solid #38bdf8;
    padding-left: 1.25rem;
    color: #94a3b8;
    font-style: italic;
    margin-top: 1rem;
    margin-bottom: 1rem;
  }}
  ul, ol {{
    margin-left: 1.5rem;
    margin-bottom: 1rem;
  }}
  li {{
    margin-bottom: 0.5rem;
  }}
  hr {{
    border: 0;
    height: 1px;
    background: #1e293b;
    margin: 2.5rem 0;
  }}
</style>
</head>
<body>
{html_text}
</body>
</html>"""

    temp_html = Path("E:/AI social Content Agent 2/ai-social-content-agent/backend/temp_guide.html")
    temp_html.write_text(full_html, encoding="utf-8")
    
    out_pdf = Path("E:/AI social Content Agent 2/ai-social-content-agent/learning_general.pdf")
    static_pdf = Path("E:/AI social Content Agent 2/ai-social-content-agent/backend/app/static/learning_general.pdf")
    
    asyncio.run(main(str(temp_html.resolve()), str(out_pdf.resolve()), 1200, 1600))
    asyncio.run(main(str(temp_html.resolve()), str(static_pdf.resolve()), 1200, 1600))
    
    if temp_html.exists():
        temp_html.unlink()
        
    print("PDF successfully generated at learning_general.pdf!")

if __name__ == "__main__":
    build_pdf()
