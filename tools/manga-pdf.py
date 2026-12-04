#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
# By Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory.
"""The manga as a PDF (owner, 4 December 2026, 01:33: "comic book needs to also be in pdf form").

   python3 tools/manga-pdf.py          writes manga.pdf beside manga.html

Each page of manga.html is photographed in headless Chromium exactly as the reader sees it (the same lettering, the
same pictures), at 2.5 times its size, and the pages are joined into one PDF, 640 × 960 points a page, the cover first.
The PDF is marked to be read right to left, as a manga is, so that a reader showing two pages side by side puts them in
the Japanese order. Run it after tools/build.py, so that manga.html is current.
"""
import asyncio, functools, http.server, io, pathlib, threading
from PIL import Image
import pikepdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCALE = 2.5


def serve(port=8794):
    """Serve the repository on localhost in a background thread, so the page loads its pictures as on the site."""
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


async def shoot(port=8794):
    """Every page of the manga as a picture: opens manga.html at #p1, #p2, … and photographs that page alone."""
    from playwright.async_api import async_playwright
    shots = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 760, "height": 1080}, device_scale_factor=SCALE)
        await pg.goto(f"http://127.0.0.1:{port}/manga.html#p1"); await pg.wait_for_timeout(1500)
        n = await pg.evaluate("document.querySelectorAll('section.page').length")
        for i in range(n):
            await pg.goto(f"http://127.0.0.1:{port}/manga.html?page={i + 1}#p{i + 1}"); await pg.wait_for_timeout(1200)   # a fresh load per page, so the page opens flat
            await pg.evaluate("document.fonts.ready")
            el = (await pg.query_selector_all("section.page"))[i]
            png = await el.screenshot(animations="disabled")
            shots.append(Image.open(io.BytesIO(png)).convert("RGB"))
        await b.close()
    return shots


def main():
    """Photograph every page, join them into manga.pdf, mark it right to left, and give it its title and licence."""
    srv = serve()
    try:
        shots = asyncio.run(shoot())
    finally:
        srv.shutdown()
    out = ROOT / "manga.pdf"
    dpi = 72 * shots[0].width / 640                 # so that each page is 640 × 960 points
    shots[0].save(out, "PDF", save_all=True, append_images=shots[1:], resolution=dpi, quality=88)
    with pikepdf.open(out, allow_overwriting_input=True) as pdf:
        pdf.Root.ViewerPreferences = pikepdf.Dictionary(Direction=pikepdf.Name.R2L)
        pdf.Root.PageLayout = pikepdf.Name.TwoPageRight
        with pdf.open_metadata() as m:
            m["dc:title"] = "Pyon! ぴょん！ Mochi & Onigiri's picture-code adventures, volume 1 (a Free Form Creations manga)"
            m["dc:creator"] = ["Dara O Shayda", "Hikari Noor Hoshino (星野ヌール)"]
            m["dc:rights"] = "© Computational Classnotes · CC BY-NC-SA 4.0"
        pdf.save(out)
    print(f"Wrote manga.pdf: {len(shots)} pages, {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
