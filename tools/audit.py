#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
"""The release audit of Pyon: run after tools/build.py, before every push.

    python3 tools/audit.py        (prints each check; the last line is "audit passed" or "audit FAILED")

It stops a release (exit status 1) when the built page or its service worker breaks a rule of the release:
the strict Content Security Policy is in place; the page calls only its own site and the CCN Cloud account ccn,
never ccn2; what the reader sees says "CCN Cloud", never "Wolfram"; nothing is kept about the person
(no cookies, no local storage, no IndexedDB); no fingerprinting APIs; the service worker never keeps the
CCN Cloud's answers; the manifest, icons and screenshots exist; the build is stamped in both files alike.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text(encoding="utf-8")
sw = (ROOT / "sw.js").read_text(encoding="utf-8")
man = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
fails = []

def check(name, ok):
    print(("ok    " if ok else "FAIL  ") + name)
    if not ok: fails.append(name)

csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html)
check("a Content-Security-Policy meta tag", bool(csp))
if csp:
    c = csp.group(1)
    check("CSP: default-src 'none'", "default-src 'none'" in c)
    check("CSP: scripts and styles by hash only", "'unsafe-inline'" not in c and "'unsafe-eval'" not in c)
    check("CSP: connect-src is the site and the CCN Cloud only", re.search(r"connect-src 'self' https://www\.wolframcloud\.com;", c) is not None)
script = "\n".join(re.findall(r"<script>(.*?)</script>", html, re.S))
check("the kernel is in the account ccn", 'const KERNEL = "https://www.wolframcloud.com/obj/ccn/PyonKernel"' in html)
check("no ccn2 address anywhere in the page", "obj/ccn2/" not in html)
visible = re.sub(r"<script>.*?</script>|<style>.*?</style>|<svg.*?</svg>", "", html, flags=re.S)
strings = " ".join(re.findall(r'"([^"\n]*)"|`([^`]*)`', script, re.S).__str__().split())
check("no 'Wolfram' in what the reader sees", "Wolfram" not in visible and not re.search(r"Wolfram(?! ?Cloud\.com)", strings.replace("wolframcloud", "")))
for api in ["localStorage", "indexedDB", "document.cookie"]:
    check(f"nothing kept about the person: no {api}", api not in script)
for api in ["deviceMemory", "hardwareConcurrency", "getBattery", "toDataURL", "getImageData", "navigator.plugins", "geolocation", "getUserMedia"]:
    check(f"no fingerprinting or device access: no {api}", api not in script)
check("no external script, style, font or image", not re.search(r'<(script|link|img)[^>]+(src|href)="https?://', html))
check("the service worker keeps only its own origin", "url.origin !== location.origin) return" in sw)
b_html = re.search(r"const APP_BUILD = '([^']+)'", html); b_sw = re.search(r"const BUILD = '([^']+)'", sw)
check("the build is stamped, and the same in the page and sw.js", bool(b_html and b_sw) and b_html.group(1) == b_sw.group(1) != "unbuilt")
check("the Update button is there", 'id="ccn-update"' in html)
check("the preview for grown-ups is said", "preview for grown-ups" in html)
for ic in man.get("icons", []) + man.get("screenshots", []):
    check(f"manifest file exists: {ic['src']}", (ROOT / ic["src"]).exists())
check("a maskable icon", any(i.get("purpose") == "maskable" for i in man.get("icons", [])))
check("screenshots narrow and wide", {s.get("form_factor") for s in man.get("screenshots", [])} >= {"narrow", "wide"})
check("the Apple touch icon exists", (ROOT / "icons/icon-180.png").exists())
check(".nojekyll, so Pages serves the files as they are", (ROOT / ".nojekyll").exists())
print("audit passed" if not fails else f"audit FAILED ({len(fails)})")
sys.exit(1 if fails else 0)
