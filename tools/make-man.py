#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
"""The Pyon manual: one manual page per function, in the style of a Linux man page (owner, 3 December 2026: "document each function in the manpages").

   python3 tools/make-man.py            write docs/man/ (Markdown, roff, HTML) from docs/man/src/*.txt and the code
   (sections: 3pyon, 3release, 3welcome, 3cubes, 3manga, 3kernel, 3vrm, 3vrmfig)
   python3 tools/make-man.py --check    only check that every function in the code has its page (tools/audit.py runs this)

The text of each page is written by hand in docs/man/src/<unit>.txt; this tool finds each function in the code, takes its
synopsis and its line from there, and refuses to write the manual while any function of the code has no page.
A page begins with a line "@@ name" (and, for a part of the code that is not a named function, "@@ name | where: <text to find>");
then sections, each a line in capitals ending with a colon (SUMMARY:, DESCRIPTION:, PARAMETERS:, RETURN VALUE:, NOTES:, EXAMPLE:, SEE ALSO:);
"INNER: a, b" names the helpers defined inside it, documented on its page. After a change to the code, run it again.
"""
import html, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MAN = ROOT / "docs" / "man"
GH = "https://github.com/lossofgenerality/ccn-pyon/blob/main/"
UNITS = {   # unit: (source, the code the line numbers count in, title)
    "pyon": ("src/pyon.html", None, "the Pyon app (index.html)"),
    "release": ("src/release.js", None, "Install and Update, shared by every page"),
    "welcome": ("src/welcome.html", None, "the welcome page (welcome.html)"),
    "cubes": ("src/cubes.html", None, "Kirakira Hop · Cubes (cubes.html)"),
    "manga": ("src/manga.html", None, "the manga (manga.html)"),
    "kernel": ("kernel/ff_pyonkernel.nb", "docs/man/src/pyonkernel-cell.txt", "PyonKernel in the CCN Cloud (Wolfram Language)"),
    "vrm": ("tools/make-vrm.py", None, "Mochi and Onigiri as VRM 1.0 avatars (tools/make-vrm.py, Python)"),
    "vrmfig": ("tools/vrm-figures.py", None, "the pictures of the VRM write-up (tools/vrm-figures.py, Python)"),
    "mangapdf": ("tools/manga-pdf.py", None, "the manga as a PDF (tools/manga-pdf.py, Python)"),
    "vrmwl": ("tools/ff_makevrm.nb", "docs/man/src/ff_makevrm-cells.txt", "Mochi and Onigiri as VRM 1.0 avatars, in the Wolfram Language (tools/ff_makevrm.nb)"),
}
ORDER = ["SUMMARY", "SYNOPSIS", "DESCRIPTION", "PARAMETERS", "RETURN VALUE", "ERRORS AND MESSAGES", "NOTES", "EXAMPLE", "SEE ALSO"]
JS = re.compile(r'^\s*(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\(([^)]*)\)'
                r'|^\s*(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:\(([^)]*)\)|([A-Za-z_$][\w$]*))\s*=>'
                r'|^\s{2,}(?:async\s+)?([A-Za-z_$][\w$]*)\s*\(([^)]*)\)\s*\{'
                r'|^\s{2,}([A-Za-z_$][\w$]*)\s*:\s*(?:async\s*)?\(([^)]*)\)\s*=>')
WL = re.compile(r'^\s*([a-z][A-Za-z0-9]*)\[([^\]]*)\]\s*:=')
PY = re.compile(r'^\s*(?:(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\(([^)]*)|class\s+([A-Za-z_]\w*)\s*[:(])')   # Python: functions, methods and classes
SKIP = {"if", "for", "while", "switch", "catch", "function", "return"}

def code_of(unit):
    src, listing, _ = UNITS[unit]
    return (ROOT / (listing or src)).read_text(encoding="utf-8").splitlines()

def functions(unit):
    """Every named function in the code of a unit: name -> (line, parameters)."""
    out = {}
    for i, l in enumerate(code_of(unit), 1):
        py = UNITS[unit][0].endswith(".py")
        wl = UNITS[unit][0].endswith(".nb")
        m = (WL if wl else PY if py else JS).match(l)
        if not m: continue
        g = m.groups()
        if py: name, params = (g[0], g[1]) if g[0] else (g[2], "")
        elif wl: name, params = g[0], g[1]
        elif g[0]: name, params = g[0], g[1]
        elif g[2]: name, params = g[2], (g[3] if g[3] is not None else g[4])
        elif g[5]: name, params = g[5], g[6]
        else: name, params = g[7], g[8]
        if name in SKIP or name in out: continue
        out[name] = (i, (params or "").strip())
    return out

def pages(unit):
    text = (MAN / "src" / f"{unit}.txt").read_text(encoding="utf-8")
    out = []
    for block in re.split(r"^@@ ", text, flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        name, _, where = head.partition("|")
        p = {"name": name.strip(), "where": where.strip().removeprefix("where:").strip(), "inner": []}
        sec = None
        for line in body.splitlines():
            m = re.match(r"^(SUMMARY|SYNOPSIS|DESCRIPTION|PARAMETERS|RETURN VALUE|ERRORS AND MESSAGES|NOTES|EXAMPLE|SEE ALSO|INNER):\s*(.*)$", line)
            if m:
                sec = m.group(1); p.setdefault(sec, [])
                if m.group(2): p[sec].append(m.group(2))
            elif sec: p[sec].append(line)
        for k in list(p):
            if isinstance(p[k], list) and k != "inner": p[k] = "\n".join(p[k]).strip()
        p["inner"] = [s.strip() for s in p.pop("INNER", "").split(",") if s.strip()]
        out.append(p)
    return out

def locate(unit, p, fns):
    lines = code_of(unit)
    if p["where"]:
        for i, l in enumerate(lines, 1):
            if p["where"] in l: return i, None
        raise SystemExit(f"{unit}: the page {p['name']} names a place not found in the code: {p['where']}")
    if p["name"] not in fns: raise SystemExit(f"{unit}: the page {p['name']} names no function in the code")
    return fns[p["name"]]

def check():
    missing, total = [], 0
    for unit in UNITS:
        fns, ps = functions(unit), pages(unit)
        covered = {p["name"] for p in ps} | {n for p in ps for n in p["inner"]}
        total += len(ps)
        missing += [f"{unit}: {n} (line {fns[n][0]})" for n in fns if n not in covered]
        for p in ps: locate(unit, p, fns)
    return missing, total

# ---------- writing ----------
def pid(unit, name): return f"{re.sub(r'[^A-Za-z0-9_]', '_', name) if name != '$' else 'dollar'}.3{unit}"
def esc(t): return html.escape(t, quote=False)
def linkify(t, unit, names):
    """Names of functions as links: name(3unit) to that section, name() to this one."""
    t = esc(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\b([A-Za-z_][\w]*)\(3(" + "|".join(UNITS) + r")\)", lambda m: f'<a href="{pid(m.group(2), m.group(1))}.html"><b>{m.group(1)}</b>(3{m.group(2)})</a>', t)
    return re.sub(r"(?<![\w$>])([A-Za-z_$][\w$]*)\(\)", lambda m: f'<a href="{pid(unit, m.group(1))}.html"><b>{esc(m.group(1))}</b>()</a>' if m.group(1) in names else m.group(0), t)

def see_also(t, unit, names):
    out = []
    for n in [x.strip() for x in t.split(",") if x.strip()]:
        m = re.match(r"^(.+?)\(3(\w+)\)$", n)
        if m and m.group(2) in UNITS: out.append(f'<a href="{pid(m.group(2), m.group(1))}.html"><b>{esc(m.group(1))}</b>(3{m.group(2)})</a>')
        elif n in names: out.append(f'<a href="{pid(unit, n)}.html"><b>{esc(n)}</b>(3{unit})</a>')
        else: out.append(esc(n))
    return "<p>" + ", ".join(out) + "</p>"

def write():
    missing, total = check()
    if missing: raise SystemExit("These functions have no manual page:\n  " + "\n  ".join(missing))
    for d in ("md", "man3", "html"): (MAN / d).mkdir(parents=True, exist_ok=True)
    allpages = []
    for unit in UNITS: allpages += [(unit, p) for p in pages(unit)]
    index = []
    for k, (unit, p) in enumerate(allpages):
        fns = functions(unit); line, params = locate(unit, p, fns)
        names = {q["name"] for u, q in allpages if u == unit}
        syn = p.get("SYNOPSIS") or (f"{p['name']}({params})" if params is not None else p["name"])
        src, listing, title = UNITS[unit]
        where = f"{src}, line {line}" if not listing else f"{src}: line {line} of the kernel's one cell" if unit == "kernel" else f"{src}: line {line} of its cells one after another ({listing})"
        url = GH + src + ("" if listing else f"#L{line}")
        head = f"{p['name']}(3{unit})"
        secs = [("NAME", f"{p['name']} — {p.get('SUMMARY', '')}"), ("SYNOPSIS", syn)]
        for s in ORDER[2:-1]:
            if p.get(s): secs.append((s, p[s]))
        if p["inner"]: secs.append(("INNER HELPERS", "Defined inside it, and documented here: " + ", ".join(p["inner"]) + "."))
        if p.get("SEE ALSO"): secs.append(("SEE ALSO", p["SEE ALSO"]))
        secs += [("SOURCE", where), ("AUTHOR", "Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes."),
                 ("COPYRIGHT", "© Computational Classnotes · CC BY-NC-SA 4.0")]
        # Markdown
        md = [f"# {head}", ""] + sum([[f"## {s}", "", ("```\n" + t + "\n```") if s in ("SYNOPSIS", "EXAMPLE") else t, ""] for s, t in secs], [])
        (MAN / "md" / f"{pid(unit, p['name'])}.md").write_text("\n".join(md), encoding="utf-8")
        # roff
        r = [f'.TH "{p["name"].upper()}" "3{unit}" "3 December 2026" "Pyon 1.0a1" "Pyon manual"']
        for s, t in secs:
            r.append(f".SH {s}")
            body = t.replace("\\", "\\e").replace("\n.", "\n\\&.")
            r.append((".nf\n" + body + "\n.fi") if s in ("SYNOPSIS", "EXAMPLE") else body.replace("\n\n", "\n.PP\n"))
        (MAN / "man3" / f"{pid(unit, p['name'])}").write_text("\n".join(r) + "\n", encoding="utf-8")
        # HTML, linked
        prev = allpages[k - 1] if k else None; nxt = allpages[k + 1] if k + 1 < len(allpages) else None
        body = []
        for s, t in secs:
            if s in ("SYNOPSIS", "EXAMPLE"): inner = f"<pre>{esc(t)}</pre>"
            elif s == "SEE ALSO": inner = see_also(t, unit, names)
            elif s == "SOURCE": inner = f'<p><a href="{url}">{esc(t)}</a></p>'
            elif s == "NAME": inner = f"<p><b>{esc(p['name'])}</b> — {linkify(p.get('SUMMARY', ''), unit, names)}</p>"
            else: inner = "".join(f"<p>{linkify(par, unit, names)}</p>" for par in t.split("\n\n"))
            body.append(f"<h2>{s}</h2><div class=\"sec\">{inner}</div>")
        nav = (f'<a href="{pid(*prev[:1], prev[1]["name"])}.html">← {esc(prev[1]["name"])}(3{prev[0]})</a>' if prev else "<span></span>") + \
              '<a href="index.html">index</a>' + \
              (f'<a href="{pid(nxt[0], nxt[1]["name"])}.html">{esc(nxt[1]["name"])}(3{nxt[0]}) →</a>' if nxt else "<span></span>")
        page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'">
<title>{esc(head)} · Pyon manual</title><link rel="stylesheet" href="man.css"></head><body>
<header><img src="../../../art/ccn-brand-stacked.png" alt="Computational Classnotes" class="logo"><div class="hl"><span>{esc(head.upper())}</span><span>Pyon manual · {esc(title)}</span><span>{esc(head.upper())}</span></div></header>
<main>{"".join(body)}</main>
<footer><div class="hl"><span>Pyon 1.0a1</span><span>3 December 2026</span><span>{esc(head.upper())}</span></div><nav>{nav}</nav></footer>
</body></html>'''
        (MAN / "html" / f"{pid(unit, p['name'])}.html").write_text(page, encoding="utf-8")
        index.append((unit, p["name"], p.get("SUMMARY", "")))
    # the index, as man -k
    rows = []
    for unit in UNITS:
        rows.append(f'<h2>{esc(unit)}(3{unit}) — {esc(UNITS[unit][2])}</h2><div class="sec"><table>')
        rows += [f'<tr><td><a href="{pid(u, n)}.html"><b>{esc(n)}</b>(3{u})</a></td><td>— {esc(s)}</td></tr>' for u, n, s in index if u == unit]
        rows.append("</table></div>")
    (MAN / "html" / "index.html").write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'">
<title>Pyon manual · man -k pyon</title><link rel="stylesheet" href="man.css"></head><body>
<header><img src="../../../art/ccn-brand-stacked.png" alt="Computational Classnotes" class="logo"><div class="hl"><span>PYON(3)</span><span>Pyon manual</span><span>PYON(3)</span></div></header>
<main><h2>NAME</h2><div class="sec"><p>Pyon manual — one page for each function of Pyon: the app, Install and Update, the welcome page, Kirakira Hop · Cubes, the manga, PyonKernel, and the code that made Mochi and Onigiri 3D (VRM), in Python and in the Wolfram Language. {len(index)} pages.</p></div>
<h2>SYNOPSIS</h2><div class="sec"><pre>$ man -k pyon</pre></div>{"".join(rows)}
<h2>SEE ALSO</h2><div class="sec"><p><a href="../../../library.html">The library</a> · <a href="../Pyon-Manual.pdf">the whole manual as one PDF</a> · <a href="../../one-language-many-worlds.html">One language, many worlds</a> · <a href="../../how-mochi-and-onigiri-became-3d.html">How Mochi and Onigiri became 3D</a> · <a href="../../how-mochi-and-onigiri-became-3d-wolfram.html">… in the Wolfram Language</a></p></div>
<h2>COPYRIGHT</h2><div class="sec"><p>© Computational Classnotes · CC BY-NC-SA 4.0</p></div></main>
<footer><div class="hl"><span>Pyon 1.0a1</span><span>3 December 2026</span><span>PYON(3)</span></div></footer></body></html>''', encoding="utf-8")
    (MAN / "html" / "man.css").write_text(CSS, encoding="utf-8")
    print(f"Wrote {len(index)} manual pages in docs/man/ (md, man3, html) and the index")
    return [f"{pid(u, n)}.html" for u, n, _ in index]

CSS = """/* the Pyon manual, in the style of a Linux man page. © Computational Classnotes · CC BY-NC-SA 4.0 */
:root{color-scheme:light dark;--fg:#1d1b20;--bg:#fdfcf8;--dim:#6c6470;--a:#5b3fb3}
@media (prefers-color-scheme:dark){:root{--fg:#e9e4ee;--bg:#17151a;--dim:#a49cab;--a:#b9a4ff}.logo{background:#fff;border-radius:8px;padding:4px}}
html{background:var(--bg);color:var(--fg)}
body{margin:0 auto;max-width:860px;padding:18px 20px 40px;font:15px/1.5 ui-monospace,"SF Mono",Menlo,Consolas,"DejaVu Sans Mono","Noto Sans Mono CJK JP",monospace}
.logo{width:160px;display:block;margin-bottom:10px}
.hl{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-weight:700}
.hl span:nth-child(2){font-weight:400;color:var(--dim)}
h2{font-size:15px;margin:22px 0 4px;font-weight:800;letter-spacing:.02em}
.sec{margin-left:7ch}
.sec p{margin:0 0 10px;white-space:pre-line}
pre{margin:0 0 10px;white-space:pre-wrap;font:inherit;font-weight:700}
a{color:var(--a)}
code{font:inherit;font-weight:700}
table{border-collapse:collapse}td{padding:1px 10px 1px 0;vertical-align:top}td:first-child{white-space:nowrap}
footer{margin-top:28px;border-top:1px solid var(--dim);padding-top:8px}
nav{display:flex;justify-content:space-between;margin-top:10px}
@media (max-width:600px){.sec{margin-left:3ch}body{font-size:14px}}
@media print{body{max-width:none}a{color:inherit}nav{display:none}}
"""

if __name__ == "__main__":
    if "--check" in sys.argv:
        missing, total = check()
        print(f"{total} manual pages; " + ("every function has its page" if not missing else "missing: " + ", ".join(missing)))
        sys.exit(1 if missing else 0)
    write()
