#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
"""Build index.html, the Pyon keypad page, from src/pyon.html, and welcome.html from src/welcome.html.

    python3 tools/build.py

1. The twelve key pictures are taken from the mockup, docs/mockups/keypad-twelve-keys.svg,
   and put into the page as one hidden SVG of <symbol>s (k-jump, k-run, ...), so that the
   keys on the page are exactly the drawings of the mockup; the space keypad's pictures and
   the two tabs come from art/space-keys.svg (k-up, k-mochi, k-newline, tab-space, ...).
2. The page is stamped with its build time (UTC), shown in its footer.
3. A hash-based Content-Security-Policy is added, as in GitHub ccn-keypad's tools/build_csp.py:
   the page may run its own one script and style only, and reach nothing but its own site and the CCN Cloud.
4. sw.js is written from src/sw.js with the same build stamped in it (the Update button compares builds).
5. welcome.html, the welcome page, is built the same way from src/welcome.html, with the poses of art/poses.svg
   (tools/poses.py); both pages get src/release.js, the shared Install and Update code, in place of the RELEASE-JS marker.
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

build = datetime.datetime.now(datetime.timezone.utc).strftime("%Y.%m.%d-%H%M")
RELEASE_JS = (ROOT / "src" / "release.js").read_text(encoding="utf-8")
POSES = (ROOT / "art" / "poses.svg").read_text(encoding="utf-8")   # made by tools/poses.py

def sha(text):
    return "'sha256-" + base64.b64encode(hashlib.sha256(text.encode("utf-8")).digest()).decode() + "'"

def page(src, out, connect):
    html = src.read_text(encoding="utf-8")
    if "<!--KEY-ART-->" not in html or "/*RELEASE-JS*/" not in html or "Content-Security-Policy" in html:
        raise SystemExit(f"{src.name} must hold <!--KEY-ART--> and /*RELEASE-JS*/, and no CSP meta tag of its own")
    html = html.replace("<!--KEY-ART-->", sprite, 1).replace("/*RELEASE-JS*/", RELEASE_JS, 1).replace("<!--POSES-->", POSES, 1)
    html = re.sub(r"const APP_BUILD = '[^']*';", f"const APP_BUILD = '{build}';", html, count=1)
    scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
    styles = re.findall(r"<style>(.*?)</style>", html, re.S)
    csp = ("default-src 'none'; "
           f"script-src {' '.join(map(sha, scripts))}; "
           f"style-src {' '.join(map(sha, styles))}; "
           f"connect-src {connect}; "
           "img-src data: 'self'; manifest-src 'self'; worker-src 'self'; "
           "base-uri 'none'; form-action 'none'; object-src 'none'")
    meta = f'<meta http-equiv="Content-Security-Policy" content="{csp}">\n'
    html = html.replace('<meta name="referrer"', meta + '<meta name="referrer"', 1)
    out.write_text(html, encoding="utf-8")
    return len(html)

n1 = page(SRC, OUT, "'self' https://www.wolframcloud.com")          # the game: its own site and the CCN Cloud
n2 = page(ROOT / "src" / "welcome.html", ROOT / "welcome.html", "'self'")   # the welcome page: its own site only
# 4. The service worker, with the same build, so that the Update button sees a new release (common/app-delivery.md, 7)
sw = (ROOT / "src" / "sw.js").read_text(encoding="utf-8")
sw = re.sub(r"const BUILD = '[^']*';", f"const BUILD = '{build}';", sw, count=1)
(ROOT / "sw.js").write_text(sw, encoding="utf-8")
print(f"Wrote index.html ({n1:,} bytes), welcome.html ({n2:,} bytes) and sw.js, build {build}")
