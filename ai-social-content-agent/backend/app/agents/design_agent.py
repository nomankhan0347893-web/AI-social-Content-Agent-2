from app.graph.state import PostState
from app.services.renderer import render_html_to_image, render_html_to_pdf, render_fallback_png_data_url
from app.core.config import settings
from app.services.llm_client import get_llm
from langchain_core.messages import HumanMessage, SystemMessage
from pathlib import Path
import time
import os
import base64
import json
import re

BASE_DIR = Path(__file__).resolve().parent.parent

DESIGN_THEMES = [
    {
        "name": "Cyber Emerald Glass",
        "primary_color": "#ffffff",
        "secondary_color": "#061314",
        "accent_color": "#10B981",
        "layout_class": "flex-col",
        "text_alignment": "text-left",
        "header_alignment": "justify-start",
        "heading_class": "text-5xl font-bold tracking-tight",
        "body_class": "text-xl font-normal leading-relaxed",
        "cards_display": "grid",
        "cta_display": "flex",
        "dynamic_styles": "backdrop-filter: blur(12px); border-radius: 16px;"
    },
    {
        "name": "Sunset Crimson Magenta",
        "primary_color": "#ffffff",
        "secondary_color": "#120716",
        "accent_color": "#E1306C",
        "layout_class": "flex-col",
        "text_alignment": "text-center",
        "header_alignment": "justify-center",
        "heading_class": "text-6xl font-extrabold tracking-tight",
        "body_class": "text-2xl font-light leading-snug",
        "cards_display": "grid",
        "cta_display": "flex",
        "dynamic_styles": "border-left: 4px solid #E1306C;"
    },
    {
        "name": "Electric Sapphire Tech",
        "primary_color": "#ffffff",
        "secondary_color": "#08101D",
        "accent_color": "#1877F2",
        "layout_class": "flex-col",
        "text_alignment": "text-left",
        "header_alignment": "justify-between",
        "heading_class": "text-4xl font-bold tracking-normal",
        "body_class": "text-lg font-medium leading-relaxed",
        "cards_display": "grid",
        "cta_display": "flex",
        "dynamic_styles": "box-shadow: 0 20px 25px -5px rgba(24, 119, 242, 0.2);"
    },
    {
        "name": "Deep Amber Gold",
        "primary_color": "#ffffff",
        "secondary_color": "#140C06",
        "accent_color": "#F59E0B",
        "layout_class": "flex-col",
        "text_alignment": "text-center",
        "header_alignment": "justify-center",
        "heading_class": "text-5xl font-black tracking-wide",
        "body_class": "text-xl font-normal leading-normal",
        "cards_display": "grid",
        "cta_display": "flex",
        "dynamic_styles": "background: linear-gradient(135deg, rgba(245, 158, 11, 0.1), transparent);"
    },
    {
        "name": "Neon Violet Pulse",
        "primary_color": "#ffffff",
        "secondary_color": "#10091D",
        "accent_color": "#8B5CF6",
        "layout_class": "flex-col",
        "text_alignment": "text-left",
        "header_alignment": "justify-start",
        "heading_class": "text-5xl font-extrabold tracking-tight",
        "body_class": "text-xl font-light leading-relaxed",
        "cards_display": "grid",
        "cta_display": "flex",
        "dynamic_styles": "border: 1px solid rgba(139, 92, 246, 0.3);"
    }
]

design_history = []

def generate_design(state: PostState):
    llm = get_llm()
    generated_text = state.get("generated_text", {})
    generated_designs = state.get("generated_designs", {})
    template_data = state.get("template_data", {})
    uploaded_content = state.get("uploaded_content", []) or []
    linkedin_format = state.get("linkedin_format", "image")
    
    brand_name = settings.brand_kit.get("brand_name", "Our Company")
    
    # 1. Inspect design history and select a DIFFERENT theme for this new run
    theme_idx = len(design_history) % len(DESIGN_THEMES)
    current_theme = DESIGN_THEMES[theme_idx]
    
    primary_color = current_theme["primary_color"]
    secondary_color = current_theme["secondary_color"]
    accent_color = current_theme["accent_color"]
    
    logo_path = settings.brand_kit.get("logo_path", "app/static/logo.png")
    
    uploaded_image_src = ""
    image_display = "none"
    for item in uploaded_content:
        if isinstance(item, str) and item.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
            try:
                with open(item, "rb") as img_file:
                    b64_data = base64.b64encode(img_file.read()).decode('utf-8')
                    ext = item.split('.')[-1].lower()
                    if ext == 'jpg': ext = 'jpeg'
                    uploaded_image_src = f"data:image/{ext};base64,{b64_data}"
                    image_display = "block"
            except Exception as e:
                pass
            break
            
    logo_full_path = os.path.abspath(os.path.join(BASE_DIR.parent, logo_path))
    logo_src = ""
    logo_display = "none"
    if os.path.exists(logo_full_path):
        try:
            with open(logo_full_path, "rb") as img_file:
                b64_data = base64.b64encode(img_file.read()).decode('utf-8')
                logo_src = f"data:image/png;base64,{b64_data}"
                logo_display = "block"
        except Exception as e:
            pass
            
    # Unified batch configuration shared across ALL selected platforms in this single run
    batch_config = {
        "layout_class": current_theme["layout_class"],
        "text_alignment": current_theme["text_alignment"],
        "header_alignment": current_theme["header_alignment"],
        "heading_class": current_theme["heading_class"],
        "body_class": current_theme["body_class"],
        "cards_display": current_theme["cards_display"],
        "cta_display": current_theme["cta_display"],
        "dynamic_styles": current_theme["dynamic_styles"]
    }
    
    # Store this theme in history so the NEXT generation run rotates to a DIFFERENT theme
    design_history.append(current_theme)
            
    jobs = []
    
    for platform, text in generated_text.items():
        config = batch_config
        
        layout_path = BASE_DIR / "templates" / "layouts" / f"{platform}.html"
        if not layout_path.exists():
            layout_path = BASE_DIR / "templates" / "layouts" / "premium_template.html"
        try:
            with open(layout_path, "r", encoding="utf-8") as f:
                html_template = f.read()
        except FileNotFoundError:
            html_template = "<html><body>Error loading premium template.</body></html>"
            
        is_carousel = (platform == "linkedin" and linkedin_format == "carousel")
        
        if is_carousel:
            style_match = re.search(r'<style>(.*?)</style>', html_template, re.DOTALL)
            style_content = style_match.group(1) if style_match else ""
            
            body_match = re.search(r'<body[^>]*>(.*?)</body>', html_template, re.DOTALL)
            inner_body_template = body_match.group(1) if body_match else html_template
            
            slides_text = []
            words = text.split()
            chunk_size = max(len(words) // 3, 10)
            for i in range(0, len(words), chunk_size):
                slides_text.append(" ".join(words[i:i+chunk_size]))
                
            combined_html = ""
            for i, slide_txt in enumerate(slides_text[:4]):
                data = template_data.get(platform, {})
                slide_html = inner_body_template.replace("{{text}}", slide_txt)
                slide_html = slide_html.replace("{{heading_text}}", data.get("heading_text", "Insight" if i>0 else brand_name))
                slide_html = slide_html.replace("{{body_text}}", slide_txt)
                slide_html = slide_html.replace("{{primary_color}}", primary_color)
                slide_html = slide_html.replace("{{secondary_color}}", secondary_color)
                slide_html = slide_html.replace("{{accent_color}}", accent_color)
                slide_html = slide_html.replace("{{brand_name}}", data.get("org_name", brand_name))
                slide_html = slide_html.replace("{{brand_tagline}}", data.get("brand_tagline", "Innovating the Future"))
                slide_html = slide_html.replace("{{uploaded_image_src}}", uploaded_image_src)
                slide_html = slide_html.replace("{{image_display}}", image_display if i==0 else "none")
                slide_html = slide_html.replace("{{logo_src}}", logo_src)
                slide_html = slide_html.replace("{{logo_display}}", logo_display)
                
                slide_html = slide_html.replace("{{layout_class}}", config.get("layout_class", "flex-col"))
                slide_html = slide_html.replace("{{text_alignment}}", config.get("text_alignment", "text-left"))
                slide_html = slide_html.replace("{{header_alignment}}", config.get("header_alignment", "justify-start"))
                slide_html = slide_html.replace("{{heading_class}}", config.get("heading_class", "text-5xl"))
                slide_html = slide_html.replace("{{body_class}}", config.get("body_class", "text-xl"))
                slide_html = slide_html.replace("{{cards_display}}", config.get("cards_display", "none") if i==0 else "none")
                slide_html = slide_html.replace("{{cta_display}}", config.get("cta_display", "none") if i==len(slides_text)-1 else "none")
                slide_html = slide_html.replace("{{dynamic_styles}}", config.get("dynamic_styles", ""))
                
                slide_html = slide_html.replace("{{card_1_title}}", data.get("card_1_title", "10x")).replace("{{card_1_desc}}", data.get("card_1_desc", "Growth"))
                slide_html = slide_html.replace("{{card_2_title}}", data.get("card_2_title", "24/7")).replace("{{card_2_desc}}", data.get("card_2_desc", "Support"))
                slide_html = slide_html.replace("{{card_3_title}}", data.get("card_3_title", "100%")).replace("{{card_3_desc}}", data.get("card_3_desc", "Uptime"))
                slide_html = slide_html.replace("{{cta_title}}", data.get("status_label", "Read More")).replace("{{cta_desc}}", "Link in bio")
                
                combined_html += f"<div style='break-after: page; page-break-after: always; width: 1080px; height: 1350px; overflow: hidden; position: relative; display: flex; flex-direction: column; box-sizing: border-box;'>{slide_html}</div>"

            width, height = 1080, 1350
            filename = f"{platform}_{int(time.time())}.pdf"
            final_html = f"<!DOCTYPE html><html><head><script src='https://cdn.tailwindcss.com'></script><style>{style_content}</style></head><body style='margin:0;padding:0;background:#05070a;'>{combined_html}</body></html>"
            
            meta = {
                "platform": platform,
                "brand_name": data.get("org_name", brand_name),
                "heading_text": data.get("heading_text", brand_name),
                "body_text": text,
                "primary_color": primary_color,
                "secondary_color": secondary_color,
                "accent_color": accent_color,
            }
            jobs.append((platform, True, final_html, filename, width, height, meta))
                
        else:
            data = template_data.get(platform, {})
            html_content = html_template.replace("{{text}}", text)
            html_content = html_content.replace("{{heading_text}}", data.get("heading_text", "Latest Update"))
            html_content = html_content.replace("{{body_text}}", text)
            html_content = html_content.replace("{{primary_color}}", primary_color)
            html_content = html_content.replace("{{secondary_color}}", secondary_color)
            html_content = html_content.replace("{{accent_color}}", accent_color)
            html_content = html_content.replace("{{brand_name}}", data.get("org_name", brand_name))
            html_content = html_content.replace("{{brand_tagline}}", data.get("brand_tagline", "Innovating the Future"))
            html_content = html_content.replace("{{uploaded_image_src}}", uploaded_image_src)
            html_content = html_content.replace("{{image_display}}", image_display)
            html_content = html_content.replace("{{logo_src}}", logo_src)
            html_content = html_content.replace("{{logo_display}}", logo_display)
            
            html_content = html_content.replace("{{layout_class}}", config.get("layout_class", "flex-col"))
            html_content = html_content.replace("{{text_alignment}}", config.get("text_alignment", "text-left"))
            html_content = html_content.replace("{{header_alignment}}", config.get("header_alignment", "justify-start"))
            html_content = html_content.replace("{{heading_class}}", config.get("heading_class", "text-5xl"))
            html_content = html_content.replace("{{body_class}}", config.get("body_class", "text-xl"))
            html_content = html_content.replace("{{cards_display}}", config.get("cards_display", "grid"))
            html_content = html_content.replace("{{cta_display}}", config.get("cta_display", "flex"))
            html_content = html_content.replace("{{dynamic_styles}}", config.get("dynamic_styles", ""))
            
            html_content = html_content.replace("{{card_1_title}}", data.get("card_1_title", "10x")).replace("{{card_1_desc}}", data.get("card_1_desc", "Growth"))
            html_content = html_content.replace("{{card_2_title}}", data.get("card_2_title", "24/7")).replace("{{card_2_desc}}", data.get("card_2_desc", "Support"))
            html_content = html_content.replace("{{card_3_title}}", data.get("card_3_title", "100%")).replace("{{card_3_desc}}", data.get("card_3_desc", "Uptime"))
            html_content = html_content.replace("{{cta_title}}", data.get("status_label", "Read More")).replace("{{cta_desc}}", "Link in bio")
            
            width, height = 1080, 1080
            if platform == "twitter":
                width, height = 1200, 675
            elif platform == "linkedin":
                width, height = 1080, 1080
            elif platform in ["facebook", "instagram"]:
                width, height = 1080, 1350
                
            filename = f"{platform}_{int(time.time())}.png"
            meta = {
                "platform": platform,
                "brand_name": data.get("org_name", brand_name),
                "heading_text": data.get("heading_text", "Latest Update"),
                "body_text": text,
                "primary_color": primary_color,
                "secondary_color": secondary_color,
                "accent_color": accent_color,
            }
            jobs.append((platform, False, html_content, filename, width, height, meta))

    # Execute all rendering jobs in parallel across worker threads
    import concurrent.futures
    
    def worker_job(args):
        plat, is_pdf, content_str, fn, w, h, meta = args
        try:
            if is_pdf:
                out_url = render_html_to_pdf(content_str, fn, width=w, height=h, meta=meta)
            else:
                out_url = render_html_to_image(content_str, fn, width=w, height=h, meta=meta)
            return plat, out_url
        except Exception as e:
            print(f"Failed to render design for {plat}: {e}")
            return plat, render_fallback_png_data_url(width=w, height=h, meta=meta)

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(worker_job, jobs))
        for plat, out_url in results:
            generated_designs[plat] = out_url
            
    return {"generated_designs": generated_designs, "design_feedback": None}
