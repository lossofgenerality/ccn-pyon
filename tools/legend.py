#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
"""Write docs/legend.md, the legend of every key, and its pictures in docs/legend/, from the page itself.

    python3 tools/build.py && python3 tools/legend.py && python3 tools/md2pdf.py docs/legend.md

The keys, their names, stand-ins, code points and what they do are read from the KEYS and PADS tables
in src/pyon.html; the pictures are cut from the built page's own SVG sprite. So the legend in the
documentation and the legend in the page (the ? button) are always the same.
"""
import datetime, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, PAGE = ROOT / "src" / "pyon.html", ROOT / "index.html"
OUT, PICS = ROOT / "docs" / "legend.md", ROOT / "docs" / "legend"

src = SRC.read_text(encoding="utf-8")
page = PAGE.read_text(encoding="utf-8")

def field(line, name):
    m = re.search(name + r': (?:"((?:[^"\\]|\\.)*)"|(0x[0-9A-Fa-f]+))', line)
    return (m.group(1) if m.group(1) is not None else m.group(2)) if m else ""

keys = {}
for line in re.findall(r'^\s*\{ id: "[^"]+",.*\},\s*$', src[src.index("const KEYS = ["):src.index("const BY =")], re.M):
    k = {n: field(line, n) for n in ("id", "cp", "sa", "en", "ja", "does")}
    keys[k["id"]] = k
pads = {name: re.findall(r'"([^"]+)"', ids) for name, ids in
        re.findall(r'^\s*(\w+):\s*\[([^\]]*)\],\s*$', src[src.index("const PADS = {"):src.index("const START")], re.M)}

# the pictures: each key's <symbol> from the built page, with the gradients it needs, as a standalone SVG
sprite = page[page.index('<svg xmlns="http://www.w3.org/2000/svg" class="sprite"'):]
sprite = sprite[:sprite.index("</svg>", sprite.index("</defs>")) + 6]
defs = re.search(r"<defs>(.*?)</defs>", sprite, re.S).group(1)
PICS.mkdir(exist_ok=True)
for id_ in keys:
    m = re.search(r'<symbol id="k-%s" viewBox="0 0 200 204">(.*?)</symbol>' % re.escape(id_), sprite, re.S)
    if not m:
        raise SystemExit(f"no picture for {id_}")
    (PICS / f"{id_}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 204" width="96" height="98"><defs>{defs}</defs>{m.group(1)}</svg>\n',
        encoding="utf-8")

TITLES = {"tricks": "Tricks, the first tab", "space": "The square, the second tab", "lamps": "The lamps, the third tab"}
now = datetime.datetime.now(datetime.timezone.utc).strftime("%d %B %Y, %H:%M UTC").lstrip("0")
md = [f"# Pyon · The legend of the keys",
      "",
      f"*What every key does, on the three keypads of the Pyon page (design, sections 14, 19 and 20). Generated {now} by `tools/legend.py` from the page's own table of keys, so that it always agrees with the page, whose ? button shows the same legend.*",
      "",
      "*By Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory*",
      "",
      "© Computational Classnotes · CC BY-NC-SA 4.0",
      ""]
for i, (pad, ids) in enumerate(pads.items(), 1):
    md += [f"## {i}. {TITLES.get(pad, pad)}", "", "| Key | Name | Stand-in · code point | What it does |", "|---|---|---|---|"]
    for id_ in dict.fromkeys(ids):
        k = keys[id_]
        cp = "U+" + k["cp"][2:].upper().rjust(4, "0")
        md.append(f'| <img src="legend/{id_}.svg" width="48" alt="{k["en"]}"> | **{k["en"]}** · {k["ja"]} | `{k["sa"]}` · {cp} | {k["does"]} |')
    md.append("")
# the program space keypad, the fourth tab: its keys are the page's, not Pyon's, so they have no code point
SPACE = [("slot", "a slot, 1 to 9", "Tap: the program kept in this slot comes back into the strip. Its picture is the program's first move."),
         ("save", "put away", "Tap it, then a slot: the strip is kept in that slot of the program space, in the Wolfram Cloud."),
         ("clear", "clear", "Tap it, then a slot: that slot is emptied.")]
for id_, _, _ in SPACE:
    m = re.search(r'<symbol id="k-%s" viewBox="0 0 200 204">(.*?)</symbol>' % id_, sprite, re.S)
    (PICS / f"{id_}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 204" width="96" height="98"><defs>{defs}</defs>{m.group(1)}</svg>\n', encoding="utf-8")
k = len(pads) + 1
md += [f"## {k}. The program space, the fourth tab", "",
       "*A shared box of nine slots in the Wolfram Cloud, made by a grown-up and opened in the grown-ups' corner by its code, or by a link ending in #code; nothing is kept on the device (design, section 21).*", "",
       "| Key | Name | What it does |", "|---|---|---|"]
md += [f'| <img src="legend/{id_}.svg" width="48" alt="{name}"> | **{name}** | {does} |' for id_, name, does in SPACE] + [""]
n = len(pads) + 2
md += [f"## {n}. The strip and the controls", "",
       "| Control | What it does |", "|---|---|",
       "| ⚑ start | The beginning of the story: the first line starts here (U+E101). |",
       "| ▶ play | Sends the story to the Wolfram Cloud (PyonKernel) as Pyon's code points and plays what comes back; while playing it shows ■, which stops. |",
       "| ↺ undo | Takes back the last thing done; on the square the creatures go home and the strip's arrows are walked again, so an empty strip leaves an empty board. |",
       "| ? legend | Shows this legend in the page. |",
       "| ⚙ grown-ups' corner | Held for a second: language, sounds, keys a row, the size of the square, the Pyon text and what is sent, phrases, and who reads them (the Cloud or the page). |",
       "| holding a key | Says the key's name aloud, in English or Japanese, without pressing it. |",
       "| tapping a line or a tile | A line tapped becomes the current one; a tile tapped does its move once. |",
       "| the tabs | Swap the keypads: tricks, the square, the lamps. Every keypad has twelve keys, four a row. |",
       "",
       f"## {n + 1}. How the keys combine",
       "",
       f"{n + 1}.1. **A line** is read left to right: who acts, then its lamps and numbers, then its moves, ending with a semicolon (the new-line key).",
       "",
       f"{n + 1}.2. **Every number in a line multiplies the whole line,** lamps included: ×2 · 💡near · jump is \"jump twice when near, never when apart\". No number is once; 0 makes the line vanish. There is no if and there are no brackets (patterns, P1 to P5, P17).",
       "",
       f"{n + 1}.3. **Who acts** holds for its line and the lines after it, until another who; Mochi at first.",
       "",
       "© Computational Classnotes · CC BY-NC-SA 4.0",
       ""]
OUT.write_text("\n".join(md), encoding="utf-8")
print(f"Wrote {OUT.relative_to(ROOT)} and {len(keys)} pictures in {PICS.relative_to(ROOT)}/")
