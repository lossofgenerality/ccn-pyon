#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
"""Draw Mochi and Onigiri in many poses, as one SVG of <symbol>s: art/poses.svg.

    python3 tools/poses.py

The two creatures are taken from the page itself (src/pyon.html, LOOKS: as drawn in GitHub ccn-voices,
web/creatures.js), so the welcome page always shows the same creatures as the game. Each pose is a symbol
"pose-<creature>-<pose>" (viewBox 0 0 240 240) made of the creature, its eyes, and a few props.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "src" / "pyon.html").read_text(encoding="utf-8")

def body(name):
    svg = re.search(name + r': `<svg viewBox="0 0 200 190">(.*?)</svg>`', src, re.S).group(1)
    eyes = {}
    for cls in ["open shut", "open", "shut", "dizzy"]:
        m = re.search(r'<g class="eyes ' + cls + r'">(.*?)</g>', svg, re.S)
        if m: eyes[cls] = m.group(1)
    bare = re.sub(r'<g class="eyes [^"]*">.*?</g>', "", svg, flags=re.S)
    bare = re.sub(r'<g class="feet">(.*?)</g>', r'<g>\1</g>', bare, flags=re.S)
    return bare, eyes

mochi, mochi_eyes = body("mochi")
onigiri, onigiri_eyes = body("onigiri")
EYES = {"mochi": {"open": mochi_eyes["open"], "shut": mochi_eyes["shut"], "dizzy": mochi_eyes["dizzy"]},
        "onigiri": {"open": onigiri_eyes["open shut"], "shut": onigiri_eyes["open shut"], "dizzy": onigiri_eyes["dizzy"]}}
# Onigiri's eyes are always smiling arcs; a wide-open look for surprise is drawn here
EYES["onigiri"]["wide"] = '<circle cx="78" cy="94" r="8" fill="#1b1b2e"/><circle cx="122" cy="94" r="8" fill="#1b1b2e"/><circle cx="81" cy="91" r="3" fill="#fff"/><circle cx="125" cy="91" r="3" fill="#fff"/>'
EYES["mochi"]["wide"] = EYES["mochi"]["open"]
BODY = {"mochi": mochi, "onigiri": onigiri}

def creature(who, eyes="open", tf=""):
    return f'<g transform="{tf}">{BODY[who]}{EYES[who][eyes]}</g>'

HEART = '<path d="M0 6 C-10 -6 -26 4 -12 18 L0 28 L12 18 C26 4 10 -6 0 6Z" fill="#ff4f86"/>'
def heart(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{HEART}</g>'
def note(x, y): return f'<g transform="translate({x} {y})" fill="#7c3aed"><ellipse cx="0" cy="18" rx="7" ry="5"/><rect x="5" y="-6" width="3" height="24"/><path d="M8 -6 q10 4 10 12 q-4 -6 -10 -6z"/></g>'
def bubble(x, y, text, fill="#fff"):
    return (f'<g transform="translate({x} {y})"><path d="M0 0 h70 a14 14 0 0 1 14 14 v20 a14 14 0 0 1 -14 14 h-44 l-12 12 l2 -12 h-16 '
            f'a14 14 0 0 1 -14 -14 v-20 a14 14 0 0 1 14 -14z" transform="translate(0 0)" fill="{fill}" stroke="#f2b86a" stroke-width="3"/>'
            f'<text x="35" y="32" text-anchor="middle" font-size="20" font-weight="700" fill="#e0456f" font-family="system-ui, sans-serif">{text}</text></g>')
def zz(x, y): return f'<g fill="#7c8cf2" font-family="system-ui, sans-serif" font-weight="800"><text x="{x}" y="{y}" font-size="22">z</text><text x="{x+18}" y="{y-16}" font-size="28">z</text><text x="{x+40}" y="{y-36}" font-size="34">Z</text></g>'
def sparkle(x, y, c="#ffc93c", s=1): return f'<path transform="translate({x} {y}) scale({s})" d="M0 -12 L3 -3 L12 0 L3 3 L0 12 L-3 3 L-12 0 L-3 -3Z" fill="{c}"/>'
def shadow(x=120, y=226, rx=56): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="9" fill="#000" opacity=".08"/>'
def lines(x, y): return f'<g stroke="#9db8ff" stroke-width="6" stroke-linecap="round"><path d="M{x} {y} h-34"/><path d="M{x+6} {y+22} h-44"/><path d="M{x} {y+44} h-30"/></g>'
def paws(c): return "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}" opacity=".7"/>' for x, y in [(30, 220), (60, 208), (90, 220)])
ARM = {"mochi": '<ellipse cx="0" cy="0" rx="13" ry="20" fill="#f3e6d3" stroke="#dcc7a8" stroke-width="4"/>',
       "onigiri": '<ellipse cx="0" cy="0" rx="12" ry="18" fill="#fafafa" stroke="#c9c9c9" stroke-width="4"/>'}
def arm(who, x, y, rot): return f'<g transform="translate({x} {y}) rotate({rot})">{ARM[who]}</g>'

# the base: the creature, 200 × 190, placed in a 240 × 240 frame
BASE = "translate(20 46)"
POSES = {
    "wave":     lambda w: shadow() + creature(w, "open", BASE) + arm(w, 196, 120, 35) + sparkle(214, 70) + sparkle(30, 60, "#ff9ab8", .8),
    "jump":     lambda w: shadow(rx=40) + creature(w, "open", "translate(20 6)") + '<g stroke="#f2b86a" stroke-width="5" stroke-linecap="round"><path d="M70 214 l-10 12"/><path d="M120 216 v14"/><path d="M170 214 l10 12"/></g>' + sparkle(36, 30) + sparkle(204, 40, "#9db8ff"),
    "run":      lambda w: shadow(130) + lines(40, 120) + creature(w, "open", "translate(40 46) rotate(-8 100 120)"),
    "flip":     lambda w: shadow() + creature(w, "dizzy", "translate(20 40) rotate(-35 100 110)") + '<path d="M40 60 a90 90 0 0 1 160 0" fill="none" stroke="#9db8ff" stroke-width="6" stroke-dasharray="10 10" stroke-linecap="round"/>' + sparkle(214, 96, "#ffc93c", .8),
    "nap":      lambda w: shadow() + creature(w, "shut", BASE) + zz(170, 70),
    "nya":      lambda w: shadow() + creature(w, "open", "translate(0 46)") + bubble(140, 18, "にゃ!"),
    "sing":     lambda w: shadow() + creature(w, "shut", BASE) + note(30, 30) + note(196, 50) + note(176, 6),
    "heart":    lambda w: shadow() + creature(w, "open", BASE) + heart(120, 10, 1.5) + heart(40, 50, .8) + heart(204, 60, .9),
    "surprise": lambda w: shadow() + creature(w, "wide", BASE) + '<g transform="translate(196 22)"><path d="M0 0 L8 42 L-8 42Z" fill="#ffc93c" stroke="#e0a400" stroke-width="3"/><circle cx="0" cy="54" r="6" fill="#ffc93c" stroke="#e0a400" stroke-width="3"/></g>',
    "walk":     lambda w: paws("#ff9ab8" if w == "mochi" else "#6fcf97") + creature(w, "open", "translate(60 40) scale(.85)"),
    "think":    lambda w: shadow() + creature(w, "open", BASE) + '<g fill="#fff" stroke="#e6dcf7" stroke-width="3"><circle cx="190" cy="64" r="6"/><circle cx="204" cy="44" r="9"/><ellipse cx="200" cy="16" rx="26" ry="16"/></g><text x="200" y="23" text-anchor="middle" font-size="20" font-family="system-ui, sans-serif">💡</text>',
}
syms = []
for who in ("mochi", "onigiri"):
    for name, f in POSES.items():
        syms.append(f'<symbol id="pose-{who}-{name}" viewBox="0 0 240 240">{f(who)}</symbol>')
# the two together: side by side, a heart between them
syms.append('<symbol id="pose-both-friends" viewBox="0 0 440 260">' + shadow(220, 246, 190)
            + creature("mochi", "open", "translate(10 64)") + creature("onigiri", "shut", "translate(230 64)")
            + heart(220, 20, 1.6) + sparkle(40, 40) + sparkle(400, 50, "#9db8ff") + '</symbol>')
syms.append('<symbol id="pose-both-hop" viewBox="0 0 440 260">' + shadow(130, 246, 50) + shadow(320, 246, 50)
            + creature("mochi", "open", "translate(10 10)") + creature("onigiri", "shut", "translate(230 60)")
            + sparkle(220, 40) + '</symbol>')
out = ('<svg xmlns="http://www.w3.org/2000/svg" class="sprite" aria-hidden="true" focusable="false">\n<!-- Pyon · Mochi and Onigiri in many poses, made by tools/poses.py from src/pyon.html. '
       '© Computational Classnotes · CC BY-NC-SA 4.0 -->\n' + "\n".join(syms) + "\n</svg>\n")
(ROOT / "art" / "poses.svg").write_text(out, encoding="utf-8")
print(f"Wrote art/poses.svg, {len(syms)} poses")
