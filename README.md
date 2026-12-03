<img src="art/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Pyon · ぴょん

*A programming language so simple that a child of 6 can teach Mochi and Onigiri, the two creatures of CCN's apps, new tricks.*

*By Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory · Computational Classnotes*

## 0. How Pyon is delivered

1. **One installable web app,** at https://lossofgenerality.github.io/ccn-pyon/: it installs on iPhones, iPads, Android, Windows, macOS, Linux and ChromeOS with its own icon, opens and plays offline, and has an **Update** button in the grown-ups' corner. No store builds (`common/app-delivery.md` in GitHub ccn-hoshino-and-colleagues). How to install and update: **[docs/mobile.md](docs/mobile.md)**. **The welcome page,** simple steps for children and parents: https://lossofgenerality.github.io/ccn-pyon/welcome.html. **The library,** the paper, the notebook Pyon Codexplained and every guide in one place: https://lossofgenerality.github.io/ccn-pyon/library.html
2. **Release:** `Pyon 1.0a1`, **a preview for grown-ups** (parents, teachers, developers), not yet for children's own use (`docs/regulatory.md`, section 7). Release notes and the owner's steps: [releases/Pyon-1.0a1.md](releases/Pyon-1.0a1.md).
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
| `paper/pyon-paper.pdf` (`.tex`) | **The paper:** *Pyon: a picture language for children in which a line is a product*, 18 pages, in the format of the Geometric Phase Lab paper. It covers the language and its algebra, the phone interface (35 screens), PyonKernel's design and code, five stories in the live kernel, safety, verification and references (`paper/README.md`). |
| `docs/how-pyon-reads.md` (`.html`, `.pdf`) | **How Pyon reads a story:** the paper. Five stories sent to the live kernel and read key by key, with the CCN Cloud's answers; the kernel's design and its Wolfram Language code, excerpted; checked independently. Page: https://lossofgenerality.github.io/ccn-pyon/docs/how-pyon-reads.html |
| `docs/api.md` | **PyonKernel, every call:** `ping` and `read`, their parameters and answers, the refusals, the release |
| `docs/privacy-and-safety.md` | **privacy and safety,** in plain words: nothing asked, nothing kept, only the story sent |
| `releases/Pyon-1.0a1.md` | **the release:** what is in it, what is held back, the owner's steps, what was tested |
| `library.html` | **the library:** the paper, the notebook Pyon Codexplained and every guide in one place; no script; built from `src/library.html` by `tools/build.py` |
| `welcome.html` | **the welcome page:** for children and parents, with Mochi and Onigiri in many poses; built from `src/welcome.html` and `art/poses.svg` (made by `tools/poses.py`) |
| `src/release.js` | the Install and Update code shared by the game and the welcome page |
| `manifest.webmanifest`, `sw.js`, `icons/` | the web app: its manifest, its service worker (written from `src/sw.js` by `tools/build.py`), its icons (from `art/icon.svg`, `art/icon-maskable.svg`) |
| `tools/audit.py` | **the release audit,** run after every build and before every push |
| `index.html` | **the keypad page:** the stage with Mochi and Onigiri and its square grid, a story of up to four strips, and three keypads swapped by tabs: tricks, the square and the lamps (design, sections 18 to 20; the program space, section 21, is held back in this release); built from `src/pyon.html` and `art/space-keys.svg` by `tools/build.py` |
| `kernel/ff_pyonkernel.nb` | **PyonKernel,** Pyon's grammar in the CCN Cloud, account `ccn`: reads a Pyon text and returns its lines and steps as JSON (design, section 18.3; `docs/api.md`); goes live when the owner evaluates it, signed in to `ccn` |
| `docs/legend.md` and `.pdf` | **the legend of the keys:** every key of the three keypads, with its picture, names, stand-in, code point and what it does, and the controls; generated from the page's own key table by `tools/legend.py` (pictures in `docs/legend/`); the page's ? button shows the same |
| `CONTEXT.md` | **for every session:** what to read first, what Pyon is, what is decided and open, and the rules |
| `docs/design-pyon.md` and `.pdf` | the design: the language, its words, free form, blocks, safety, sharing, levels, the CCN Cloud, the owner's questions, and the talks of 28 November 2026 (section 14) |
| `docs/plan.md` and `.pdf` | **the next plans** (28 November 2026): the order of work, and the decisions waiting for the owner |
| `docs/ideology.md` and `.pdf` | **the ideology:** why we build Pyon as we do, above all to teach children to make their own neural nets |
| `docs/patterns.md` and `.pdf` | **captured patterns:** the rules found while designing Pyon (the vanishing zero, otherwise as 1 − *c*, repeating as multiplying, flat lines, nesting for experts, code points under pictures, policy in the Cloud, a monoid makes the grammar small …), for the free-form language and CCN's other little languages |
| `docs/regulatory.md` and `.pdf` | **the regulatory document:** what Pyon must disclose or abide by with young people: children's data in the CCN Cloud, AI-model helpers (Article 50), operators switched off per account, teaching keys, and what must be settled before children use it |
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
