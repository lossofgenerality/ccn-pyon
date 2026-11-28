#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
"""Build index.html, the Pyon keypad page, from src/pyon.html.

    python3 tools/build.py

1. The twelve key pictures are taken from the mockup, docs/mockups/keypad-twelve-keys.svg,
   and put into the page as one hidden SVG of <symbol>s (k-jump, k-run, ...), so that the
   keys on the page are exactly the drawings of the mockup; the space keypad's pictures and
   the two tabs come from art/space-keys.svg (k-up, k-mochi, k-newline, tab-space, ...).
2. The page is stamped with its build time (UTC), shown in its footer.
3. A hash-based Content-Security-Policy is added, as in GitHub ccn-keypad's tools/build_csp.py:
   the page may run its own one script and style only, and reach nothing but the Wolfram Cloud.
"""
import base64, datetime, hashlib, pathlib, re
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "src" / "pyon.html", ROOT / "index.html"
ART = ROOT / "docs" / "mockups" / "keypad-twelve-keys.svg"
SPACE = ROOT / "art" / "space-keys.svg"   # the space keypad and the two tabs, drawn as <symbol>s already
NAMES = ["jump", "run", "flip", "nap", "nya", "note", "heart", "surprise", "wait", "twice", "thrice", "stop"]
SVG = "http://www.w3.org/2000/svg"

ET.register_namespace("", SVG)
root = ET.parse(ART).getroot()
defs = root.find(f"{{{SVG}}}defs")
keys = [g for g in root if g.tag == f"{{{SVG}}}g"]
if len(keys) != len(NAMES):
    raise SystemExit(f"expected {len(NAMES)} keys in {ART.name}, found {len(keys)}")

def inner(el):
    return "".join(ET.tostring(c, encoding="unicode") for c in el)

def bare(s):   # drop the namespace declarations ElementTree repeats on every element
    return s.replace(' xmlns="http://www.w3.org/2000/svg"', "")

symbols = "".join(f'<symbol id="k-{n}" viewBox="0 0 200 204">{bare(inner(g))}</symbol>' for n, g in zip(NAMES, keys))
space = ET.parse(SPACE).getroot()
space_defs = "".join(bare(ET.tostring(c, encoding="unicode")) for c in space.find(f"{{{SVG}}}defs"))
space_syms = "".join(bare(ET.tostring(c, encoding="unicode")) for c in space if c.tag == f"{{{SVG}}}symbol")
sprite = (f'<svg xmlns="{SVG}" class="sprite" aria-hidden="true" focusable="false">'
          f'<defs>{bare(inner(defs))}{space_defs}</defs>{symbols}{space_syms}</svg>')

html = SRC.read_text(encoding="utf-8")
if "<!--KEY-ART-->" not in html or "Content-Security-Policy" in html:
    raise SystemExit("src/pyon.html must hold <!--KEY-ART--> and no CSP meta tag of its own")
html = html.replace("<!--KEY-ART-->", sprite, 1)
build = datetime.datetime.now(datetime.timezone.utc).strftime("%Y.%m.%d-%H%M")
html = re.sub(r"const APP_BUILD = '[^']*';", f"const APP_BUILD = '{build}';", html, count=1)

def sha(text):
    return "'sha256-" + base64.b64encode(hashlib.sha256(text.encode("utf-8")).digest()).decode() + "'"

scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
styles = re.findall(r"<style>(.*?)</style>", html, re.S)
csp = ("default-src 'none'; "
       f"script-src {' '.join(map(sha, scripts))}; "
       f"style-src {' '.join(map(sha, styles))}; "
       "connect-src https://www.wolframcloud.com; "
       "img-src data:; base-uri 'none'; form-action 'none'; object-src 'none'")
meta = f'<meta http-equiv="Content-Security-Policy" content="{csp}">\n'
html = html.replace('<meta name="referrer"', meta + '<meta name="referrer"', 1)
OUT.write_text(html, encoding="utf-8")
print(f"Wrote {OUT.name}, build {build}, {len(html):,} bytes")
