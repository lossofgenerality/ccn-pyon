#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
"""Print the Pyon manual to PDF, from the web pages that tools/make-man.py writes (run that first):
   docs/man/pdf/<page>.pdf, one for each page, linking to each other by name, and docs/man/Pyon-Manual.pdf, the whole
   manual in one file with an index at the front, linking within itself. Needs Playwright with Chromium.
   python3 tools/make-man-pdf.py"""
import asyncio, pathlib, re, tempfile, shutil
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
MAN = ROOT / "docs" / "man"
HTML = MAN / "html"
PRINT = "@page{size:A4;margin:16mm 14mm}body{max-width:none;padding:0;font-size:11.5px}nav{display:none}.logo{width:120px}a{color:#3b2a8a}"

async def main():
    pages = sorted(p for p in HTML.glob("*.html") if p.name != "index.html")
    tmp = pathlib.Path(tempfile.mkdtemp())
    shutil.copy(HTML / "man.css", tmp / "man.css")
    from PIL import Image   # a small copy of the logo for print, so that each PDF stays small
    im = Image.open(ROOT / "art" / "ccn-brand-stacked.png"); im.thumbnail((320, 320)); im.save(tmp / "logo.png", optimize=True)
    logo = (tmp / "logo.png").as_uri()
    (MAN / "pdf").mkdir(exist_ok=True)
    for p in pages:   # one page each: links to the other pages' PDFs, by relative name
        t = p.read_text(encoding="utf-8")
        t = re.sub(r'href="([^"/:]+)\.html"', r'href="\1.pdf"', t).replace("../../../art/ccn-brand-stacked.png", logo)
        t = t.replace("</head>", f"<style>{PRINT}</style></head>").replace('content="default-src', 'content="img-src file: \'self\'; default-src')
        (tmp / p.name).write_text(t, encoding="utf-8")
    # the whole manual: the index, then every page, each with an anchor
    idx = (HTML / "index.html").read_text(encoding="utf-8")
    main_idx = re.search(r"<main>(.*)</main>", idx, re.S).group(1)
    main_idx = re.sub(r'href="([^"/:]+)\.html"', r'href="#\1"', main_idx).replace('href="../Pyon-Manual.pdf"', 'href="#top"')
    body = [f'<section id="top">{main_idx}</section>']
    for p in pages:
        t = p.read_text(encoding="utf-8")
        head = re.search(r'<div class="hl">(.*?)</div>', t, re.S).group(0)
        m = re.search(r"<main>(.*)</main>", t, re.S).group(1)
        m = re.sub(r'href="([^"/:]+)\.html"', r'href="#\1"', m)
        body.append(f'<section class="pg" id="{p.stem}">{head}{m}</section>')
    (tmp / "all.html").write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>The Pyon manual</title>
<link rel="stylesheet" href="man.css"><style>{PRINT}.pg{{break-before:page}}.cover{{text-align:center;padding-top:60mm}}.cover h1{{font-size:28px}}</style></head><body>
<div class="cover"><img src="{logo}" alt="Computational Classnotes" width="220"><h1>The Pyon manual</h1><p>One page for each function: the app, Install and Update, the welcome page,<br>Kirakira Hop · Cubes, the manga and PyonKernel.</p>
<p>Pyon 1.0a1 · 3 December 2026<br>Dara O Shayda and Hikari Noor Hoshino (星野ヌール)<br>AI System Programming Laboratory, Computational Classnotes</p><p>© Computational Classnotes · CC BY-NC-SA 4.0</p></div>
<div class="pg">{"".join(body)}</div></body></html>''', encoding="utf-8")
    foot = '<div style="font:9px monospace;width:100%;text-align:center;color:#666">Pyon manual · <span class="pageNumber"></span> / <span class="totalPages"></span> · © Computational Classnotes · CC BY-NC-SA 4.0</div>'
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page()
        for p in pages:
            await pg.goto((tmp / p.name).as_uri()); await pg.pdf(path=str(MAN / "pdf" / (p.stem + ".pdf")), format="A4", print_background=True)
        await pg.goto((tmp / "all.html").as_uri())
        await pg.pdf(path=str(MAN / "Pyon-Manual.pdf"), format="A4", print_background=True, display_header_footer=True,
                     header_template="<div></div>", footer_template=foot, margin={"top": "16mm", "bottom": "18mm", "left": "14mm", "right": "14mm"})
        await b.close()
    shutil.rmtree(tmp)
    print(f"Wrote {len(pages)} PDFs in docs/man/pdf/ and docs/man/Pyon-Manual.pdf")

asyncio.run(main())
