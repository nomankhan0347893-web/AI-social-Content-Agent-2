import sys
sys.path.insert(0, '.')

from app.services.renderer import render_html_to_image

html = """<html><body style="background:navy;color:white;padding:40px;">
<h1>Test Brand</h1>
<p>Hello World - this is a test design</p>
</body></html>"""

try:
    result = render_html_to_image(html, 'test_render.png', width=1200, height=627)
    print('SUCCESS:', result)
except Exception as e:
    import traceback
    traceback.print_exc()
    print('ERROR:', e)
