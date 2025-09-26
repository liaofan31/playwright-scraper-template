from __future__ import annotations

from playwright.async_api import async_playwright


async def fetch_title(url: str) -> str:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        try:
            await page.goto(url, timeout=30000)
            title = await page.title()
            return title
        finally:
            await browser.close()
