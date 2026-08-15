import asyncio
import time
from playwright.async_api import async_playwright

async def main():
    start = time.time()
    try:
        async with async_playwright() as p:
            print("Launching msedge...")
            browser = await p.chromium.launch(channel="msedge", headless=True)
            page = await browser.new_page()
            await page.set_content("<html><body><h1>Hello Edge</h1></body></html>")
            await page.screenshot(path="test_edge.png")
            await browser.close()
            print("SUCCESS. Saved test_edge.png")
    except Exception as e:
        print("ERROR:", e)
    print(f"Elapsed: {time.time() - start:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())
