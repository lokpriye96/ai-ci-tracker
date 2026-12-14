"""Shared headless-Chrome launcher for tools/render_preview.py and tests/check_layout.py."""
import os
import shutil


async def launch(p):
    exe = os.environ.get("CHROME_PATH") or shutil.which("google-chrome") or shutil.which("chromium")
    kw = {"args": ["--no-sandbox"]}
    if exe:
        kw["executable_path"] = exe
    return await p.chromium.launch(**kw)


async def block_analytics(page):
    # never count our own renders as visits
    await page.route("**/*", lambda r: r.abort() if "goatcounter" in r.request.url or "gc.zgo" in r.request.url else r.continue_())
