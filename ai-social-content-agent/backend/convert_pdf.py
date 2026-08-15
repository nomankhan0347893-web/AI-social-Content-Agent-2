from playwright.sync_api import sync_playwright
import re
from pathlib import Path

def convert_to_pdf():
    md_file = Path("E:/AI social Content Agent 2/ai-social-content-agent/learning_general.md")
    md_text = md_file.read_text(encoding="utf-8")
    
    # Escape HTML special chars except tags
    html = md_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    
    # Simple regex conversions
    html = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', html, flags=re.M)
    html = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', html, flags=re.M)
    html = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', html, flags=re.M)
    html = re.sub(r'```(.*?)```', r'<pre><code>\1</code></pre>', html, flags=re.S)
    html = re.sub(r'`([^`]+)`', r'<code>\1</code>', html)
    html = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', html)
    
    paragraphs = html.split("\n\n")
    formatted_p = []
    for p in paragraphs:
        p_str = p.strip()
        if p_str and not p_str.startswith("<h") and not p_str.startswith("<pre"):
            formatted_p.append(f"<p>{p_str}</p>")
        else:
            formatted_p.append(p_str)
            
    html_body = "\n".join(formatted_p)
    
    full_html = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {
    font-family: 'Segoe UI', Arial, sans-serif;
    padding: 40px;
    background: #0f172a;
    color: #f8fafc;
    line-height: 1.6;
  }
  h1 { font-size: 26px; font-weight: 800; color: #38bdf8; border-bottom: 2px solid #334155; padding-bottom: 8px; margin-top: 20px; }
  h2 { font-size: 20px; font-weight: 700; color: #34d399; margin-top: 24px; border-bottom: 1px solid #334155; padding-bottom: 6px; }
  h3 { font-size: 16px; font-weight: 600; color: #fbbf24; margin-top: 18px; }
  p { margin-bottom: 12px; font-size: 14px; color: #cbd5e1; white-space: pre-wrap; }
  code { background: #1e293b; color: #38bdf8; padding: 3px 6px; border-radius: 4px; font-size: 13px; font-family: Consolas, monospace; }
  pre { background: #011627; padding: 14px; border-radius: 8px; overflow-x: auto; border: 1px solid #1e293b; margin: 12px 0; }
  pre code { background: transparent; padding: 0; color: #d6deeb; }
</style>
</head>
<body>
""" + html_body + """
</body>
</html>"""

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(full_html)
        
        pdf_path1 = Path("E:/AI social Content Agent 2/ai-social-content-agent/learning_general.pdf")
        pdf_path2 = Path("E:/AI social Content Agent 2/ai-social-content-agent/backend/app/static/learning_general.pdf")
        
        page.pdf(path=str(pdf_path1), format="A4", margin={"top":"20mm","bottom":"20mm","left":"15mm","right":"15mm"}, print_background=True)
        page.pdf(path=str(pdf_path2), format="A4", margin={"top":"20mm","bottom":"20mm","left":"15mm","right":"15mm"}, print_background=True)
        browser.close()
        
    print("Exported PDF successfully!")

if __name__ == "__main__":
    convert_to_pdf()
