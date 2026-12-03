#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
"""Make the PDF beside a Markdown document of this repository, in the house style of its documents.

    python3 tools/md2pdf.py docs/user-guide.md       # writes docs/user-guide.pdf

Pandoc turns the Markdown into HTML; headless Chrome (through Playwright) prints it, so that
Japanese and colour emoji are drawn with Noto Sans CJK JP and Noto Color Emoji.
"""
import pathlib, subprocess, sys, tempfile, asyncio

CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font: 10.5pt/1.45 "Noto Sans CJK JP", "Noto Sans", "Noto Color Emoji", sans-serif; color: #1f2937; }
h1 { color: #c2410c; font-size: 20pt; line-height: 1.2; margin: 0 0 10pt; }
h2 { color: #1e3a5f; font-size: 13.5pt; border-bottom: 1.5px solid #cbd5e1; padding-bottom: 3pt; margin: 18pt 0 8pt; }
h3 { color: #1e3a5f; font-size: 11.5pt; margin: 14pt 0 6pt; }
em { color: #374151; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9.5pt; }
th { background: #eef2f7; text-align: left; }
th, td { border: 1px solid #d5dbe3; padding: 4pt 6pt; vertical-align: top; }
code { font: 9pt "DejaVu Sans Mono", monospace; background: #f3f4f6; padding: 0 2pt; border-radius: 2pt; }
pre { background: #f3f4f6; padding: 6pt 8pt; border-radius: 4pt; }
pre code { padding: 0; }
blockquote { border-left: 3px solid #fdba74; margin: 6pt 0; padding: 0 0 0 10pt; color: #374151; }
ol, ul { padding-left: 18pt; }
img { max-width: 100%; height: auto; }
"""

async def pdf(html, out):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = await b.new_page()
        await page.goto(html.as_uri())
        await page.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
        await b.close()

for name in sys.argv[1:]:
    md = pathlib.Path(name).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        css, html = pathlib.Path(tmp, "style.css"), pathlib.Path(tmp, "doc.html")
        css.write_text(CSS, encoding="utf-8")
        subprocess.run(["pandoc", str(md), "-f", "gfm", "-s", "--metadata", f"pagetitle={md.stem}",
                        "--resource-path", str(md.parent),   # pictures beside the document, such as docs/legend/
                        "--css", str(css), "--embed-resources", "-o", str(html)], check=True)
        asyncio.run(pdf(html, md.with_suffix(".pdf")))
    print("Wrote", md.with_suffix(".pdf").name)
