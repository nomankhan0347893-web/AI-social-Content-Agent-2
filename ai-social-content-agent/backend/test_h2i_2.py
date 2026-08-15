from html2image import Html2Image
import time

start = time.time()
hti = Html2Image()
html = "<html><body style='background: white; padding: 20px;'><h1>Test Html2Image</h1></body></html>"
css = "body { font-family: sans-serif; }"

try:
    print("Capturing screenshot...")
    paths = hti.screenshot(html_str=html, css_str=css, save_as='test_h2i_2.png', size=(1080, 1080))
    print("SUCCESS:", paths)
except Exception as e:
    import traceback
    traceback.print_exc()
    print("ERROR:", e)

print(f"Elapsed: {time.time() - start:.2f}s")
