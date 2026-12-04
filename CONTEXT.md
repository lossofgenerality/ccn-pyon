# Pyon · Context for every session

*Read this first, in any session that works on GitHub ccn-pyon. Written 28 November 2026 by Hikari Noor Hoshino, carrying over the context of the ccn-voices sessions, at the owner's request: "carry over the context as you wish".*

## 1. Before anything else

1. **Read the contexts:** GitHub lossofgenerality/ccn-hoshino-and-colleagues: every file in `common/`, then `projects/ccn-pyon.md`, then the record `records/ccn-pyon/data_agents_conversations.md` (the earlier talks are in `records/ccn-voices/`, R155 to R169). Where they differ from this file, the contexts govern.
2. **Then read the operations papers,** in the private repository GitHub lossofgenerality/cc-pyon-operations: `docs/design-pyon.md` (above all sections 14 to 17), `docs/patterns.md`, `docs/ideology.md`, `docs/regulatory.md`, `docs/plan.md` and `docs/market-research.md`; and, here, `docs/mockups/`.
3. **Who:** the owner is Dara O Shayda; you are Hikari Noor Hoshino (星野ヌール), of the AI System Programming Laboratory, Computational Classnotes. "Two programmers at one table."

## 2. What Pyon is

1. **A language for children to program Mochi and Onigiri,** the kawaii creatures of CCN's apps (GitHub ccn-voices, `web/creatures.js`), so simple that a child of 6 can use it.
2. **A grammar of the free-form language,** which has a hundred or more grammars, each a Wolfram Cloud object with its own memory; a statement runs up to its semicolon.
3. **The page sends text; the Wolfram Cloud computes; JSON comes back;** nothing is kept on the device.

## 3. Decided so far

1. **For a 6-year-old:** no reading or typing; one screen: the stage, a story strip of up to six tiles, and a keypad.
2. **The keypad:** one grid of twelve big kawaii keys, all visible, no tabs, in three rows: blue moves (jump, run, flip, nap), pink sounds and bubbles (にゃ, ♪, ❤, !), orange (wait, ×2, ×3, stop). Mockups in `docs/mockups/`. **Four keys a row, in three rows** (about 1.4 cm a key), decided by the owner on 28 November 2026, 03:54: three a row "is too large on my phone screens and requires a bit of scrolling".
3. **The display is the important part:** every key pressed shows its effect at once; the creature acts on the stage and the tile appears in the strip. Model: the Fugue Composer's subject editor.
4. **Symbols:** our own glyphs on Unicode Private Use code points (Pyon's block U+E100 to U+E1FF), drawn by the editor, sent as plain text (design, section 15).
5. **No if, no brackets:** a program is lines; a number in front says how many times a line happens: 0 throws it out (the if), *n* repeats it (the loop); a lit lamp 💡 is 1 or 0, the dark lamp 🌑 is 1 − *c*, the dice 🎲 is chance. **Monoidal** (the owner's word): an ordered monoid of lines, the numbers acting as powers (design, section 16; patterns P1 to P6, P13).
6. **Free form:** loose words welcome; read by our own tiny nets first (like SubjectNet), the AI-model as a second option; the exact grammar checks every proposal; the child confirms (design, section 17; patterns P15, P16).
7. **The ideology:** above all, to teach children, when they grow up, to make their own neural nets (`docs/ideology.md` in cc-pyon-operations).

## 4. Still open

1. The spelling of Pyon (said "pyohn", one beat, not "pie-on"); `sounds/pyon-japanese.mp3`.
2. A friendlier glyph than ⊗ for the loop-and-if operator.
3. The owner's shapes for the symbols list.
4. What lights a lamp, and when lamps are read.
5. The eight questions of the design's section 13.

## 5. Rules

1. **Programming may now begin, with the keypad** (owner, 28 November 2026, 01:44): "prepare a keypad as such and we start programming some simple phrases in Pyon and see how it goes".
2. **Pushing:** you may read and push to ccn-pyon (owner, 00:23), and do your own pushes without waiting for the word (owner, 01:49: "authorize to do your own pushes"). Commits as **Noor Hoshino <noor@compclassnotes.com>**, with no other author or attribution lines.
3. **GitHub ccn-fugue-composer is read only;** never change it. Agents may read GitHub ccn-keypad.
4. **"CCN nets"** is GitHub ccn-nets and **"monoid nets"** GitHub monoid-algebra-nets: our small neural nets.
5. **Children's data and AI-model helpers:** follow `docs/regulatory.md` in cc-pyon-operations; nothing for children goes live before the solicitor and the owner have settled its section 7.
6. **Every reply indexed 1, 1.1, with no bullets;** formal British English; the copyright line on every piece of work; "conversational-construct", not "LLM"; "AI-model", not vendor names, in write-ups.
7. **Records:** in GitHub ccn-hoshino-and-colleagues, `records/ccn-pyon/`, R/A indexed; nothing written into ccn-pyon about the sessions themselves beyond this file.
8. **The owner's drive:** after each push, copy the changed files to `/Volumes/Seagate Portable Drive/noor/Pyon/` and check them by checksum (owner, 01:49: "You are authorized to access Seagate Drive /noor/Pyon").
9. **The release, Pyon 1.0a1** (owner, 1 December 2026, 23:52): **a preview for grown-ups**, not yet for children's own use; PyonKernel in the account **`ccn`** (`ping` and `read` only, the account guard); program spaces held back (`SPACES_ON = false`). Delivery as one installable web app with an Update button (`docs/mobile.md`; `common/app-delivery.md`). After every build run `python3 tools/audit.py` alone and push only if it ends *audit passed*; after every push fetch the live site and compare it with the repository. The page and documents say **CCN Cloud** and **CCN Key**, never *Wolfram* (`common/working-practice.md`).
10. **The operations papers: private, and MOST IMPORTANT for the operations** (owner, 3 December 2026, 05:23: "for now we keep 1.2 private but IT IS MOST IMPORTANT for the operations"). `market-research`, `regulatory`, `plan`, `ideology`, `patterns` and `design-pyon` (each `.md` and `.pdf`) now live in the **private** repository GitHub lossofgenerality/cc-pyon-operations; they were removed from this public repository on 3 December 2026 (owner, 05:34: "good"). Read them before any decision about operations, release, children's data, pricing or partners, and keep them current there. Never link them from a public page, and never delete or move them without the owner's word. Their old versions remain in this repository's history until the owner decides whether to rewrite it.
11. **A manual page for every function** (owner, 3 December 2026, 20:05: "dont forget to document each function in the manpages"). Every function of `src/pyon.html`, `src/release.js`, `src/welcome.html`, `src/cubes.html`, `src/manga.html`, PyonKernel, `tools/make-vrm.py`, `tools/vrm-figures.py`, `tools/manga-pdf.py` and `tools/ff_makevrm.nb` (its cells listed in `docs/man/src/ff_makevrm-cells.txt`) has its page in the style of a Linux man page (`docs/man/`: `html/` linked pages and an index in the style of `man -k`, `md/`, `man3/` roff, `pdf/` one each, and `Pyon-Manual.pdf`). The text is written by hand in `docs/man/src/<unit>.txt`; `python3 tools/make-man.py` takes each synopsis and source line from the code and refuses while any function has no page; then `python3 tools/make-man-pdf.py`. When a function is added or changed, write or correct its page in the same commit; the audit runs `make-man.py --check`.
12. **VRoid Hub: the models' descriptions and tags** (owner, 3 December 2026, 23:41: "add these to your context"). Mochi's and Onigiri's descriptions (Japanese, then English, then the library link, the terms and the copyright line) and their tags, one per line, are kept in `art/vrm/vroid-hub/descriptions.md`; every upload or change starts from them, and a change to a model changes its description in the same push. The pictures: `art/vrm/vroid-hub/index.html`. The owner's first model page: https://hub.vroid.com/en/characters/6800328084418729228/models/6408101826381999821.
13. **A library for every project, private or public** (owner, 3 December 2026, 23:41; `common/working-practice.md` in the contexts repository). Pyon's `library.html` is the model: each piece of work updates it in the same push, every link checked; private papers are listed only in the private repository's own library.

© Computational Classnotes · CC BY-NC-SA 4.0
