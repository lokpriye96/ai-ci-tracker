"""
Re-take docs/dashboard_preview.png (the README screenshot) from the current docs/index.html.

    python tools/render_preview.py

Runs in both GitHub workflows after the dashboard is rebuilt, so the README picture always shows
the same numbers as the live dashboard. Needs Playwright (pip install playwright; python -m playwright install chromium).
"""
import asyncio
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from browser import block_analytics, launch  # noqa: E402

OUT = ROOT / "docs" / "dashboard_preview.png"


async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await launch(p)
        pg = await b.new_page(viewport={"width": 1440, "height": 911}, device_scale_factor=2040 / 1440, color_scheme="light")
        await block_analytics(pg)
        await pg.goto((ROOT / "docs" / "index.html").as_uri())
        await pg.wait_for_timeout(1200)
        await pg.screenshot(path=str(OUT))
        await b.close()
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    asyncio.run(main())
