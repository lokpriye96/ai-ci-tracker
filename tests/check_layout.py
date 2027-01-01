"""
Visual check of the dashboard: every tab (Overview, Insights, Competitor brief, Evidence) at 360, 390, 768, 1024
and 1440 px, light and dark. Fails (exit 1) on text cut off by its card, overlapping chart labels,
text under 9.5 px, a page wider than the screen, a competitor brief that needs more than one
printed page, or a script error.

    python tests/check_layout.py

Runs in both GitHub workflows before anything is committed. Needs Playwright; skips if it is missing.
"""
import asyncio
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from browser import block_analytics, launch  # noqa: E402

WIDTHS = [360, 390, 768, 1024, 1440]
VIEWS = ["overview", "insights", "brief", "evidence"]
# Each view is also checked with a wide fallback font, as a visitor (or GitHub's runner) without Inter would see it.
FONTS = [None, '"DejaVu Sans", "Liberation Sans", Arial, sans-serif']
PROBE = """() => {
 const vis = e => e.offsetParent !== null, out = [];
 document.querySelectorAll('svg').forEach(sv => {
   if (!vis(sv)) return;
   const box = (sv.closest('.card,section,article,.panel') || sv.parentElement).getBoundingClientRect();
   const ts = [...sv.querySelectorAll('text')].map(t => [t, t.getBoundingClientRect()]).filter(x => x[1].width);
   ts.forEach(([t, b]) => {
     if (b.left < box.left - 1 || b.right > box.right + 1) out.push('cut off: "' + t.textContent + '"');
     if (b.height < 9.5) out.push('tiny text: "' + t.textContent + '"');
   });
   // rotated labels (matrix column headers) have overlapping boxes but do not collide: skip them
   const flat = ts.filter(([t]) => !/rotate/.test(t.getAttribute('transform') || ''));
   for (let i = 0; i < flat.length; i++) for (let j = i + 1; j < flat.length; j++) {
     const a = flat[i][1], c = flat[j][1];
     const ix = Math.min(a.right, c.right) - Math.max(a.left, c.left), iy = Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top);
     if (ix > 1 && iy > 1) out.push('overlap: "' + flat[i][0].textContent + '" / "' + flat[j][0].textContent + '"');
   }
 });
 document.querySelectorAll('.dot, .kpi, .vchip, button').forEach(e => {
   if (vis(e) && e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible') out.push('cut off: "' + e.textContent.trim().slice(0, 30) + '"');
 });
 if (document.documentElement.scrollWidth > innerWidth + 1) out.push('page wider than screen');
   // text cut short with an ellipsis ("…") is a visible flaw too
  document.querySelectorAll('body *').forEach(e => {
    if (e.offsetParent === null || !e.textContent.trim()) return;
    const cs = getComputedStyle(e);
    if (cs.textOverflow === 'ellipsis' && e.scrollWidth > e.clientWidth + 1) out.push('text cut off with "…": "' + e.textContent.trim().slice(0, 40) + '"');
  });
  return [...new Set(out)];
}"""


async def print_check(browser, page_file, font):
    """Every competitor brief must print on one A4 page."""
    import re
    pg = await browser.new_page(viewport={"width": 1440, "height": 900})
    await block_analytics(pg)
    await pg.goto(page_file.as_uri())
    out = []
    for firm in await pg.evaluate("CI_DATA.companies"):
        await pg.emulate_media(media="screen")
        await pg.evaluate("c => openBrief(c, false)", firm)
        await pg.emulate_media(media="print")
        await pg.wait_for_timeout(150)
        pdf = await pg.pdf(prefer_css_page_size=True, print_background=True)
        n = len(re.findall(rb"/Type\s*/Page[^s]", pdf))
        if n != 1:
            out.append(f"print{' wide-font' if font else ''}: the {firm} brief needs {n} pages")
    await pg.close()
    return out


async def main():
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print("layout check skipped: Playwright not installed")
        return
    import tempfile
    page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
    tmp = Path(tempfile.mkdtemp())
    problems = []
    async with async_playwright() as p:
        b = await launch(p)
        for font in FONTS:
          for scheme in ("light", "dark"):
            for w in WIDTHS:
                pg = await b.new_page(viewport={"width": w, "height": 900}, color_scheme=scheme)
                errs = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                await block_analytics(pg)
                html = page if not font else page.replace("</head>", f"<style>body, svg text {{ font-family: {font} !important; }}</style></head>", 1)
                f = tmp / ("wide.html" if font else "index.html")
                f.write_text(html, encoding="utf-8")
                await pg.goto(f.as_uri())
                await pg.wait_for_timeout(500)
                tag = f"{scheme} {w}px" + (" wide-font" if font else "")
                for v in VIEWS:
                    btn = pg.locator(f'[data-view="{v}"]').first
                    if await btn.count():
                        await btn.click()
                        await pg.wait_for_timeout(300)
                    problems += [f"{tag} {v}: {x}" for x in await pg.evaluate(PROBE)]
                problems += [f"{tag}: script error {e}" for e in errs]
                await pg.close()
          problems += await print_check(b, tmp / ("wide.html" if font else "index.html"), font)
        await b.close()
    for x in problems:
        print(x)
    if problems:
        sys.exit(f"layout check FAILED: {len(problems)} problem(s)")
    print(f"layout check passed: {len(WIDTHS)} widths x {len(VIEWS)} views x light/dark x 2 fonts, every brief prints on one page")


if __name__ == "__main__":
    asyncio.run(main())
