from html2image import Html2Image
import os

hti = Html2Image(output_path='.')
html_content = "<html><body style='background: navy; color: white; padding: 40px;'><h1>Test Brand</h1><p>Html2Image works!</p></body></html>"
css_content = "body { font-family: sans-serif; }"

try:
    paths = hti.screenshot(html_str=html_content, css_str=css_content, save_as='test_h2i.png', size=(1080, 1080))
    print("SUCCESS:", paths)
except Exception as e:
    import traceback
    traceback.print_exc()
    print("ERROR:", e)
