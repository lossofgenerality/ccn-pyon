<img src="art/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Pyon · ぴょん

*A programming language so simple that a child of 6 can teach Mochi and Onigiri, the two creatures of CCN's apps, new tricks.*

*By Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory · Computational Classnotes*

## 0. How Pyon is delivered

1. **One installable web app,** at https://lossofgenerality.github.io/ccn-pyon/: it installs on iPhones, iPads, Android, Windows, macOS, Linux and ChromeOS with its own icon, opens and plays offline, and has an **Update** button in the grown-ups' corner. No store builds (`common/app-delivery.md` in GitHub ccn-hoshino-and-colleagues). How to install and update: **[docs/mobile.md](docs/mobile.md)**. **The welcome page,** simple steps for children and parents: https://lossofgenerality.github.io/ccn-pyon/welcome.html. **The library,** the paper, the notebook Pyon Codexplained and every guide in one place: https://lossofgenerality.github.io/ccn-pyon/library.html. **The manga,** ぴょん！ PYON! Volume 1, read from right to left: https://lossofgenerality.github.io/ccn-pyon/manga.html. **Kirakira Hop · Cubes,** the islands as stacks of cubes, played with Pyon keys: https://lossofgenerality.github.io/ccn-pyon/cubes.html
2. **Release:** `Pyon 1.0a1`, **a preview for grown-ups** (parents, teachers, developers), not yet for children's own use (the regulatory paper, section 7, kept privately). Release notes and the owner's steps: [releases/Pyon-1.0a1.md](releases/Pyon-1.0a1.md). The public announcement, for parents and programmers, with the LinkedIn post: [releases/Pyon-1.0a1-announcement.md](releases/Pyon-1.0a1-announcement.md); the covers, with the islands of cubes, in `art/covers/` (drawn by `tools/covers.py`), with the LinkedIn article cover at 1920 × 1080 (16:9) and the feature image at 1200 × 644.
3. **Its kernel:** PyonKernel in the CCN Cloud, account `ccn`: https://www.wolframcloud.com/obj/ccn/PyonKernel ([docs/api.md](docs/api.md)).

## 1. What Pyon is

1. **One program, seen three ways:** picture keys and tiles for the youngest; free form, in their own words, in English or Japanese; and short Pyon text for those ready to type. Whichever a child uses, the other two follow at once.
2. **The display answers every key:** a key tapped, and the creature does it on the screen at once, while its tile appears in the story strip.
3. **Safe by design:** a Pyon trick is data, never code to the browser. It can move the creatures, make them speak and make their little sounds, and nothing else.
4. **Also from the CCN Cloud:** a `CCNCreatures` package turns Wolfram expressions into Pyon tricks, for tricks made from mathematics and data.

## 2. The name

1. **ぴょん** is the sound of a light hop in Japanese manga.
2. **Said as one quick syllable,** "pyo", with a short humming ん held for one beat: "pyohn", never "pie-on". Hear it in `sounds/pyon-japanese.mp3`.
3. Whether to keep this spelling is still open (design, section 14.1).

## 3. What is here

| Path | What it is |
|---|---|
| `docs/mobile.md` | **read first: Pyon on every device:** installing, the screen on a phone, the Update button; screenshots in `docs/screenshots/` |
| `docs/user-guide.md` | **the user guide:** the screen, a first story, the rules of the language, stories to try, the grown-ups' corner, what to do when something goes wrong |
| `notebooks/Pyon-Codexplained.nb` (`.pdf`) | **Pyon Codexplained** (*codexplain*: code explain, as in explain something by its construction code): a notebook that explains Pyon cell by cell: the one rule, the keys, reading a line, the stage and the lamps, reading a story, watching a story (sliders, and your own story), the algebra checked, the kernel around the reader, and the live kernel compared, read only. The code is PyonKernel's own, run locally. Nothing in it deploys or writes to the CCN Cloud. |
| `paper/pyon-paper.pdf` (`.tex`) | **The paper:** *Pyon: a picture language for children in which a line is a product*, 20 pages, December 2026, DOI [10.13140/RG.2.2.22314.25287](https://doi.org/10.13140/RG.2.2.22314.25287), [on ResearchGate](https://www.researchgate.net/publication/418730105_Pyon_A_monoidal_picture_language), [on Wolfram Community](https://community.wolfram.com/t/pyon-a-monoidal-picture-language/28758), in the format of the Geometric Phase Lab paper. It covers the language and its algebra, the phone interface (35 screens), PyonKernel's design and code, five stories in the live kernel, safety, verification and references (`paper/README.md`). |
| `docs/how-pyon-reads.md` (`.html`, `.pdf`) | **How Pyon reads a story:** the paper. Five stories sent to the live kernel and read key by key, with the CCN Cloud's answers; the kernel's design and its Wolfram Language code, excerpted; checked independently. Page: https://lossofgenerality.github.io/ccn-pyon/docs/how-pyon-reads.html |
| `docs/man/` | **The Pyon manual:** one page for each function (248), in the style of a Linux man page: `html/` (linked, with an index as `man -k`), `md/`, `man3/` (roff: `man -l docs/man/man3/run.3cubes`), `pdf/` and `Pyon-Manual.pdf`. Written in `docs/man/src/*.txt`; built by `tools/make-man.py` and `tools/make-man-pdf.py`. Page: https://lossofgenerality.github.io/ccn-pyon/docs/man/html/ |
| `docs/one-language-many-worlds.md` (`.html`, `.pdf`) | **One language, many worlds:** why Pyon has no dimension, as C# has none; Kirakira Hop rebuilt as islands of cubes. |
| `docs/api.md` | **PyonKernel, every call:** `ping` and `read`, their parameters and answers, the refusals, the release |
| `docs/privacy-and-safety.md` | **privacy and safety,** in plain words: nothing asked, nothing kept, only the story sent |
| `releases/Pyon-1.0a1.md` | **the release:** what is in it, what is held back, the owner's steps, what was tested |
| `library.html` | **the library:** the paper, the notebook Pyon Codexplained and every guide in one place; no script; built from `src/library.html` by `tools/build.py` |
| `manga.html`, `manga-img/` | **the manga** ぴょん！ PYON! Volume 1: 26 pages, read right to left, seven chapters teaching the keys, and the Kirakira Hop adventure in colour (its pictures from GitHub ccn-casual-games, read only); the CCN Comic Kit's page engine turned for manga; built from `src/manga.html` and `src/manga-img/` by `tools/build.py` |
| `manga.pdf` | **The manga as a PDF:** all 26 pages, 640 × 960 points each, marked to read right to left; made by `tools/manga-pdf.py` from the pages as the reader sees them. |
| `cubes.html` | **Kirakira Hop · Cubes:** a new version of Kirakira Hop (CCN Casual Games, which stays as it is). The islands are stacks of unit cubes on a whole-number lattice; moves are Pyon keys (→ ← ↑ and the jump, ×2 ×3 repeat a line); 8 levels with a par in keys, Shizuku flowers and the Gloom; Install and Update; built from `src/cubes.html` by `tools/build.py` |
| `art/vrm/` | **Mochi and Onigiri in 3D:** `mochi.vrm` and `onigiri.vrm` (VRM 1.0, tiny stub feet, humanoid skeleton, expressions, spring bones, MToon), their thumbnails, turnaround and expression sheets; built by `tools/make-vrm.py`. |
| `docs/how-mochi-and-onigiri-became-3d.md` (`.html`, `.pdf`), `docs/img/vrm/` | **How Mochi and Onigiri became 3D:** the VRM avatars built from code, stage by stage, with 13 figures drawn by the real VRM loader (`tools/vrm-figures.py`). |
| `docs/how-mochi-and-onigiri-became-3d-wolfram.md` (`.html`, `.pdf`), `tools/ff_makevrm.nb` (`.pdf`), `art/vrm/wolfram/`, `docs/img/vrm-wl/` | **… in the Wolfram Language:** the same avatars built by a Wolfram notebook, drawn in it at every stage, and checked against the Python files (the same file; the same pictures in the VRM loader). |
| `art/vrm/vroid-hub/` | **Pictures for VRoid Hub:** every picture of each model, captioned, with the copyright line. |
| `welcome.html` | **the welcome page:** for children and parents, with Mochi and Onigiri in many poses; built from `src/welcome.html` and `art/poses.svg` (made by `tools/poses.py`) |
| `src/release.js` | the Install and Update code shared by the game and the welcome page |
| `manifest.webmanifest`, `sw.js`, `icons/` | the web app: its manifest, its service worker (written from `src/sw.js` by `tools/build.py`), its icons (from `art/icon.svg`, `art/icon-maskable.svg`) |
| `tools/audit.py` | **the release audit,** run after every build and before every push |
| `index.html` | **the keypad page:** the stage with Mochi and Onigiri and its square grid, a story of up to four strips, and three keypads swapped by tabs: tricks, the square and the lamps (design, sections 18 to 20; the program space, section 21, is held back in this release); built from `src/pyon.html` and `art/space-keys.svg` by `tools/build.py` |
| `kernel/ff_pyonkernel.nb` | **PyonKernel,** Pyon's grammar in the CCN Cloud, account `ccn`: reads a Pyon text and returns its lines and steps as JSON (design, section 18.3; `docs/api.md`); goes live when the owner evaluates it, signed in to `ccn` |
| `docs/legend.md` and `.pdf` | **the legend of the keys:** every key of the three keypads, with its picture, names, stand-in, code point and what it does, and the controls; generated from the page's own key table by `tools/legend.py` (pictures in `docs/legend/`); the page's ? button shows the same |
| `CONTEXT.md` | **for every session:** what to read first, what Pyon is, what is decided and open, and the rules |
| *(private)* | **The operations papers** (design, plan, ideology, patterns, regulatory, market research) are kept privately in GitHub lossofgenerality/cc-pyon-operations, the owner's private repository (3 December 2026). |
| `docs/mockups/` | pictures only, not code: the twelve kawaii keys, and the keys on a phone (28 November 2026) |
| `sounds/pyon-japanese.mp3` | ぴょん, said in Japanese (Open JTalk): normal, slow, and "ぴょん、ぴょん！" |
| `LICENSE.md` | CC BY-NC-SA 4.0 |

## 4. Its neighbours

| Where | What Pyon takes from it |
|---|---|
| GitHub ccn-voices, `web/creatures.js`; `docs/creatures.md` | Mochi and Onigiri themselves, their moods and sounds, their bios and the etymology of their names |
| GitHub ccn-voices, `docs/design-creature-agents.md` | the creatures as AI-model agents that write Pyon tricks, built on the EU AI Act's transparency rules |
| GitHub ccn-voices, `docs/design-creatures-travel.md` | the creatures carrying their Pyon tricks from app to app |
| GitHub ccn-keypad | the pictorial keypad Pyon's keys are built on |
| **"CCN nets"** (GitHub ccn-nets) and **"monoid nets"** (GitHub monoid-algebra-nets) | our own small neural nets, such as SubjectNet and TensorNets, the model for Pyon's own free-form readers (design, section 17) |
| GitHub ccn-fugue-composer, `ui/fugue-composer-ui_v004.html`, section 1 | the model of a display that answers every key, with keys, a staff and text in step; **read only, never changed** |

## 5. The record

The record of the conversations behind Pyon is kept in GitHub ccn-hoshino-and-colleagues, `records/ccn-pyon/`, and its context in `projects/ccn-pyon.md` there. The earlier talks are in `records/ccn-voices/`, R155 to R169.

---
© Computational Classnotes · CC BY-NC-SA 4.0
