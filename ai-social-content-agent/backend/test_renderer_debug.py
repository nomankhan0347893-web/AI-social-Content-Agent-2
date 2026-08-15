import sys
sys.path.insert(0, '.')

from app.services.renderer import render_html_to_image
print("Imported renderer")

try:
    print("Calling render")
    res = render_html_to_image(
        "", 
        "test_render.png", 
        width=1080, 
        height=1080,
        brand_name="Test Brand",
        text="This is a very long text " * 20
    )
    print("SUCCESS:", res)
except Exception as e:
    print("ERROR:", e)
