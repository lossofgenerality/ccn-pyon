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
import base64, datetime, hashlib, json, pathlib, re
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

# 1b. The keys whose picture shows a creature also come as the other creature and as both (owner, 2 December 2026, 02:11:
#     "I should see onigiri on the buttons not mochi"; 02:13: make a copy for each). Only the body is swapped; the key's own
#     face, pose and props stay. Mochi's keys (jump, run, flip, nap) gain -onigiri and -both; Onigiri's (stop) gains -mochi and -both.
import copy
SVGNS = f"{{{SVG}}}"
def is_mochi_body(e):
    f, st, rx = e.get("fill", ""), e.get("stroke", ""), e.get("rx", "")
    return (e.tag == SVGNS + "path" and (f in ("#f3e6d3", "#ffb3c1") or st == "#f3e6d3")) or \
           (e.tag == SVGNS + "ellipse" and (rx == "62" and f == "#f3e6d3" or f == "#e3d2bb"))
def is_onigiri_body(e):
    f = e.get("fill", "")
    return (e.tag == SVGNS + "path" and f == "#fafafa") or (e.tag == SVGNS + "rect" and f == "#1f3b2d") or \
           (e.tag == SVGNS + "circle" and f == "#ff8c1a") or (e.tag == SVGNS + "ellipse" and f == "#e8e8e8")
ONI_BACK = ('<path d="M44 58 L52 24 L74 46 Z" fill="#fafafa" stroke="#c9c9c9" stroke-width="4" stroke-linejoin="round"/>'
            '<path d="M156 58 L148 24 L126 46 Z" fill="#fafafa" stroke="#c9c9c9" stroke-width="4" stroke-linejoin="round"/>'
            '<path d="M100 30 C150 30 172 120 160 150 C150 172 50 172 40 150 C28 120 50 30 100 30Z" fill="#fafafa" stroke="#c9c9c9" stroke-width="4"/>'
            '<rect x="52" y="128" width="96" height="40" rx="8" fill="#1f3b2d"/><circle cx="100" cy="148" r="6" fill="#ff8c1a"/>')
ONI_FEET = '<ellipse cx="74" cy="168" rx="11" ry="6" fill="#e8e8e8"/><ellipse cx="126" cy="168" rx="11" ry="6" fill="#e8e8e8"/>'
MOCHI_BACK = ('<path d="M150 140 q34 -6 24 -36 q-6 -16 -18 -8" fill="none" stroke="#f3e6d3" stroke-width="12" stroke-linecap="round"/>'
              '<path d="M48 70 L58 30 L84 58 Z" fill="#f3e6d3"/><path d="M152 70 L142 30 L116 58 Z" fill="#f3e6d3"/>'
              '<path d="M56 62 L61 42 L74 56 Z" fill="#ffb3c1"/><path d="M144 62 L139 42 L126 56 Z" fill="#ffb3c1"/>'
              '<ellipse cx="100" cy="112" rx="62" ry="58" fill="#f3e6d3" stroke="#dcc7a8" stroke-width="4"/>')
MOCHI_FEET = '<ellipse cx="76" cy="166" rx="12" ry="7" fill="#e3d2bb"/><ellipse cx="124" cy="166" rx="12" ry="7" fill="#e3d2bb"/>'
def creature_group(g):
    """the group inside a key that draws its creature, and which creature it is"""
    for e in g.iter(SVGNS + "g"):
        kids = list(e)
        if any(is_mochi_body(c) for c in kids) and any(c.get("rx") == "62" for c in kids): return e, "mochi"
        if any(c.tag == SVGNS + "rect" and c.get("fill") == "#1f3b2d" for c in kids): return e, "onigiri"
    return None, None
def swapped(cg, who):
    """the creature group's insides, drawn as the other creature: its body swapped, the face moved to fit"""
    face = "".join(bare(ET.tostring(c, encoding="unicode")) for c in cg if not (is_mochi_body(c) if who == "mochi" else is_onigiri_body(c)))
    if who == "mochi": return ONI_BACK + ONI_FEET + f'<g transform="translate(0 -12)">{face}</g>'
    return MOCHI_BACK + f'<g transform="translate(0 12)">{face}</g>' + MOCHI_FEET
FORMS = {}
for n, g in zip(NAMES, keys):
    cg, who = creature_group(g)
    if cg is None: continue
    other = "onigiri" if who == "mochi" else "mochi"
    original = "".join(bare(ET.tostring(c, encoding="unicode")) for c in cg)
    alt = swapped(cg, who)
    t = cg.get("transform", "")
    pair = {who: original, other: alt}
    both = (f'<g transform="translate(100 104) scale(0.66) translate(-100 -104) translate(-56 6)"><g transform="{t}">{pair["mochi"]}</g></g>'
            f'<g transform="translate(100 104) scale(0.66) translate(-100 -104) translate(56 6)"><g transform="{t}">{pair["onigiri"]}</g></g>')
    full = bare(inner(g)); cg_xml = bare(ET.tostring(cg, encoding="unicode"))
    if cg_xml not in full: raise SystemExit(f"cannot find the creature in key {n}")
    head = cg_xml[:cg_xml.index(">") + 1]
    symbols += f'<symbol id="k-{n}-{other}" viewBox="0 0 200 204">{full.replace(cg_xml, head + alt + "</g>", 1)}</symbol>'
    symbols += f'<symbol id="k-{n}-both" viewBox="0 0 200 204">{full.replace(cg_xml, both, 1)}</symbol>'
    FORMS[n] = who
print("keys drawn for each creature:", FORMS)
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
    html = html.replace("const KEY_FORMS = {};", "const KEY_FORMS = " + json.dumps(FORMS) + ";", 1)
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
# 3b. The library: a page with no script, only the poses and its own style (owner, 3 December 2026: the page with all the notebooks and PDFs)
def static_page(src, out):
    html = src.read_text(encoding="utf-8")
    if "<!--POSES-->" not in html or "Content-Security-Policy" in html or "<script" in html:
        raise SystemExit(f"{src.name} must hold <!--POSES-->, no script, and no CSP meta tag of its own")
    html = html.replace("<!--POSES-->", POSES, 1)
    styles = re.findall(r"<style>(.*?)</style>", html, re.S)
    csp = ("default-src 'none'; script-src 'none'; "
           f"style-src {' '.join(map(sha, styles))}; "
           "img-src data: 'self'; base-uri 'none'; form-action 'none'; object-src 'none'")
    html = html.replace('<meta name="referrer"', f'<meta http-equiv="Content-Security-Policy" content="{csp}">\n<meta name="referrer"', 1)
    out.write_text(html, encoding="utf-8")
    return len(html)

n3 = static_page(ROOT / "src" / "library.html", ROOT / "library.html")
# 3c. The manga (owner, 3 December 2026): one page with its own script, the key pictures and the poses; it reaches nothing but its own site
def manga_page(src, out):
    html = src.read_text(encoding="utf-8")
    if "<!--KEY-ART-->" not in html or "<!--POSES-->" not in html or "Content-Security-Policy" in html:
        raise SystemExit(f"{src.name} must hold <!--KEY-ART--> and <!--POSES-->, and no CSP meta tag of its own")
    html = html.replace("<!--KEY-ART-->", sprite, 1).replace("<!--POSES-->", POSES, 1)
    scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
    styles = re.findall(r"<style>(.*?)</style>", html, re.S)
    csp = ("default-src 'none'; "
           f"script-src {' '.join(map(sha, scripts))}; "
           f"style-src {' '.join(map(sha, styles))}; "
           "img-src data: 'self'; base-uri 'none'; form-action 'none'; object-src 'none'")
    html = html.replace('<meta name="referrer"', f'<meta http-equiv="Content-Security-Policy" content="{csp}">\n<meta name="referrer"', 1)
    out.write_text(html, encoding="utf-8")
    return len(html)

n4 = manga_page(ROOT / "src" / "manga.html", ROOT / "manga.html")
(ROOT / "manga-img").mkdir(exist_ok=True)
for f in sorted((ROOT / "src" / "manga-img").glob("*.jpg")): (ROOT / "manga-img" / f.name).write_bytes(f.read_bytes())
# 4. The service worker, with the same build, so that the Update button sees a new release (common/app-delivery.md, 7)
sw = (ROOT / "src" / "sw.js").read_text(encoding="utf-8")
sw = re.sub(r"const BUILD = '[^']*';", f"const BUILD = '{build}';", sw, count=1)
(ROOT / "sw.js").write_text(sw, encoding="utf-8")
print(f"Wrote index.html ({n1:,} bytes), welcome.html ({n2:,} bytes), library.html ({n3:,} bytes), manga.html ({n4:,} bytes) and sw.js, build {build}")
