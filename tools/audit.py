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
# the welcome page
wel = (ROOT / "welcome.html").read_text(encoding="utf-8")
wcsp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', wel)
check("welcome: a Content-Security-Policy, its own site only", bool(wcsp) and "default-src 'none'" in wcsp.group(1) and "connect-src 'self';" in wcsp.group(1))
check("welcome: no inline style attributes (the policy would block them)", 'style="' not in re.sub(r"<style>.*?</style>", "", wel, flags=re.S))
check("page: no inline style attributes", 'style="' not in re.sub(r"<style>.*?</style>", "", html, flags=re.S))
check("both pages carry the same Install and Update code", "const PyonRelease" in html and "const PyonRelease" in wel and "/*RELEASE-JS*/" not in html + wel)
check("welcome: the same build", f"const APP_BUILD = '{b_sw.group(1) if b_sw else ''}'" in wel)
check("welcome: Install, Update and Play", all(x in wel for x in ['id="ccn-install"', 'id="ccn-update"', 'href="index.html"']))
check("page: Install, Update and the way to the welcome page", all(x in html for x in ['id="ccn-install"', 'id="ccn-update-bar"', 'href="welcome.html"']))
check("welcome: the CCN logo", 'src="art/ccn-brand-stacked.png"' in wel)
check("welcome: nothing kept about the person", not any(a in wel for a in ["localStorage", "indexedDB", "document.cookie"]))
check("the service worker keeps the welcome page", "'welcome.html'" in sw)
# the library (3 December 2026)
lib = (ROOT / "library.html").read_text(encoding="utf-8")
lcsp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', lib)
check("library: a Content-Security-Policy with no script and no connections", bool(lcsp) and "script-src 'none'" in lcsp.group(1) and "connect-src" not in lcsp.group(1))
check("library: no inline style attributes", 'style="' not in re.sub(r"<style>.*?</style>", "", lib, flags=re.S))
check("library: the CCN logo and the copyright line", 'src="art/ccn-brand-stacked.png"' in lib and "© Computational Classnotes · CC BY-NC-SA 4.0" in lib)
check("library: every file it links to exists", all((ROOT / h).exists() for h in re.findall(r'href="([^":#]+)"', lib) if not h.startswith("http")))
check("welcome: the way to the library", 'href="library.html"' in wel)
check("library: the operations papers stay off every public page (owner, 3 December 2026)", not any(f"docs/{d}" in page for page in (lib, wel, html) for d in ("market-research", "regulatory", "plan.", "ideology", "patterns", "design-pyon")))
# the manga (3 December 2026)
mg = (ROOT / "manga.html").read_text(encoding="utf-8")
mcsp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', mg)
check("manga: a Content-Security-Policy that reaches its own site only", bool(mcsp) and "connect-src 'self';" in mcsp.group(1) and "wolframcloud" not in mcsp.group(1) and "default-src 'none'" in mcsp.group(1))
check("manga: Install and Update, the same code and build as the game", all(x in mg for x in ['id="ccn-install"', 'id="ccn-update"', "const PyonRelease", f"const APP_BUILD = '{b_sw.group(1) if b_sw else ''}'"]) and "/*RELEASE-JS*/" not in mg)
check("the service worker keeps the manga and its pictures", "'manga.html'" in sw and "'manga-img/kk-meadow.jpg'" in sw)
check("manga: no inline style attributes, no external script, style, font or image", 'style="' not in re.sub(r"<style>.*?</style>", "", mg, flags=re.S) and not re.search(r'<(script|link|img)[^>]+(src|href)="https?://', mg))
check("manga: every picture it shows exists", all((ROOT / h).exists() for h in re.findall(r'src="([^":]+)"', mg)))
check("manga: the copyright line, the key pictures and the poses", "© Computational Classnotes · CC BY-NC-SA 4.0" in mg and 'id="k-again"' in mg and 'id="pose-both-hop"' in mg)
check("manga: Kirakira Hop is said to be not written in Pyon", "not written in Pyon" in mg)
check("library: the way to the manga", 'href="manga.html"' in lib)
# Kirakira Hop · Cubes (3 December 2026)
cb = (ROOT / "cubes.html").read_text(encoding="utf-8")
ccsp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', cb)
check("cubes: a Content-Security-Policy that reaches its own site only", bool(ccsp) and "connect-src 'self';" in ccsp.group(1) and "wolframcloud" not in ccsp.group(1))
check("cubes: Install and Update, the same code and build as the game", all(x in cb for x in ['id="ccn-install"', 'id="ccn-update"', "const PyonRelease", f"const APP_BUILD = '{b_sw.group(1) if b_sw else ''}'"]))
check("cubes: the Pyon keys it uses, the poses and the copyright line", all(f'id="k-{k}"' in cb for k in ["left", "right", "up", "jump", "jump-onigiri", "twice", "thrice"]) and 'id="pose-mochi-walk"' in cb and "© Computational Classnotes · CC BY-NC-SA 4.0" in cb)
check("cubes: no inline style attributes and nothing from outside", 'style="' not in re.sub(r"<style>.*?</style>", "", cb, flags=re.S) and not re.search(r'<(script|link|img)[^>]+(src|href)="https?://', cb))
check("the service worker keeps the cubes game; the library links it", "'cubes.html'" in sw and 'href="cubes.html"' in lib)
# the manual: one page for each function (owner, 3 December 2026: "document each function in the manpages")
import subprocess as _sp
_mm = _sp.run([sys.executable, str(ROOT / "tools" / "make-man.py"), "--check"], capture_output=True, text=True)
check("manual: every function of the code has its page (tools/make-man.py --check)", _mm.returncode == 0)
_mh = ROOT / "docs" / "man" / "html"
_n = int(re.search(r"(\d+) manual pages", _mm.stdout).group(1)) if _mm.returncode == 0 else -1
check("manual: the pages are written (html, md, man3, pdf) and the whole manual's PDF", _n > 0 and all(len(list((ROOT / "docs" / "man" / d).glob("*"))) >= _n for d in ("md", "man3", "pdf")) and len(list(_mh.glob("*.3*.html"))) == _n and (ROOT / "docs" / "man" / "Pyon-Manual.pdf").exists())
check("manual: no broken link among its pages", all((h.parent / x).resolve().exists() for h in _mh.glob("*.html") for x in re.findall(r'href="([^"#]+)', h.read_text(encoding="utf-8")) if "://" not in x))
check("library: the way to the manual", 'href="docs/man/html/index.html"' in lib)
# Mochi and Onigiri in 3D (3 December 2026)
for _n in ("mochi", "onigiri"):
    _b = (ROOT / "art" / "vrm" / f"{_n}.vrm").read_bytes() if (ROOT / "art" / "vrm" / f"{_n}.vrm").exists() else b""
    _js = json.loads(_b[20:20 + int.from_bytes(_b[12:16], "little")]) if _b[:4] == b"glTF" else {}
    check(f"vrm: {_n}.vrm is VRM 1.0 with its humanoid, expressions, springs and licence", _js.get("extensions", {}).get("VRMC_vrm", {}).get("specVersion") == "1.0"
          and all(b in _js["extensions"]["VRMC_vrm"]["humanoid"]["humanBones"] for b in ("hips", "spine", "head", "leftFoot", "rightFoot", "leftHand", "rightHand"))
          and "blink" in _js["extensions"]["VRMC_vrm"]["expressions"]["preset"] and "VRMC_springBone" in _js["extensions"]
          and "CC BY-NC-SA 4.0" in _js["extensions"]["VRMC_vrm"]["meta"]["copyrightInformation"])
check("library: the way to the 3D models", 'href="art/vrm/mochi.vrm"' in lib)
check("vrm write-up: md, html and pdf, its 13 figures, and in the library", all((ROOT / "docs" / f"how-mochi-and-onigiri-became-3d.{e}").exists() for e in ("md", "html", "pdf"))
      and len(list((ROOT / "docs" / "img" / "vrm").glob("*.png"))) == 13 and 'href="docs/how-mochi-and-onigiri-became-3d.html"' in lib)
_wl = (ROOT / "docs" / "how-mochi-and-onigiri-became-3d-wolfram.md").read_text(encoding="utf-8") if (ROOT / "docs" / "how-mochi-and-onigiri-became-3d-wolfram.md").exists() else ""
_cells = re.findall(r"```wolfram\n(.*?)\n```", _wl, re.S)
check("vrm in Wolfram: md, html, pdf, notebook and its printout, 7 figures, both avatars, in the library", all((ROOT / p).exists() for p in ("docs/how-mochi-and-onigiri-became-3d-wolfram.html", "docs/how-mochi-and-onigiri-became-3d-wolfram.pdf", "tools/ff_makevrm.nb", "tools/ff_makevrm.pdf", "art/vrm/wolfram/mochi.vrm", "art/vrm/wolfram/onigiri.vrm"))
      and len(list((ROOT / "docs" / "img" / "vrm-wl").glob("*.png"))) == 7 and 'href="docs/how-mochi-and-onigiri-became-3d-wolfram.html"' in lib)
check("vrm in Wolfram: the manual's cells listing is the write-up's 17 cells", len(_cells) == 17 and (ROOT / "docs" / "man" / "src" / "ff_makevrm-cells.txt").read_text(encoding="utf-8") == "\n\n".join(_cells) + "\n")
check("library: the VRoid Hub pictures page, its zips, and the Wolfram avatars", 'href="art/vrm/vroid-hub/index.html"' in lib and 'href="art/vrm/wolfram/mochi.vrm"' in lib and all((ROOT / "art" / "vrm" / "vroid-hub" / f).exists() for f in ("index.html", "mochi-vroid-hub-pictures.zip", "onigiri-vroid-hub-pictures.zip")))
check("the manga as a PDF, in the library", (ROOT / "manga.pdf").exists() and 'href="manga.pdf"' in lib)
check("no .wl or .m files anywhere", not [p for p in ROOT.rglob("*") if p.suffix in (".wl", ".m") and ".git" not in p.parts and "node_modules" not in p.parts])
print("audit passed" if not fails else f"audit FAILED ({len(fails)})")
sys.exit(1 if fails else 0)
