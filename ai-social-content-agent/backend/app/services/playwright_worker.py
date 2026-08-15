import sys
import asyncio
from playwright.async_api import async_playwright

import os

async def main(html_path, out_path, width, height):
    async with async_playwright() as p:
        try:
            browser = await p.chromium.launch(headless=True, channel="msedge")
        except Exception:
            try:
                browser = await p.chromium.launch(headless=True)
            except Exception:
                browser = await p.chromium.launch(headless=True, channel="chrome")
            
        page = await browser.new_page(viewport={"width": int(width), "height": int(height)})
        
        abs_path = os.path.abspath(html_path).replace("\\", "/")
        file_url = f"file:///{abs_path}"
        
        try:
            await page.goto(file_url, wait_until="load", timeout=15000)
        except Exception as e:
            print(f"Playwright goto warning: {e}")
            
        await page.wait_for_timeout(500)
        
        if out_path.lower().endswith(".pdf"):
            await page.pdf(path=out_path, width=f"{width}px", height=f"{height}px", print_background=True)
        else:
            await page.screenshot(path=out_path)
            
        await browser.close()

if __name__ == "__main__":
    if len(sys.argv) == 5:
        asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]))
