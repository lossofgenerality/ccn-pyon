<img src="ccn-brand-stacked.png" alt="Computational Classnotes" width="200">

# The images of the Pyon paper

*For `paper/pyon-paper.pdf`, "Pyon: a picture language for children in which a line is a product" (December 2026, DOI [10.13140/RG.2.2.22314.25287](https://doi.org/10.13140/RG.2.2.22314.25287)). By Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.*

**Pyon** (ぴょん) is a picture language for children. A child presses picture keys to write a story, and two friends play it: **Mochi** (もち), a soft round rice cake with cat ears, and **Onigiri** (おにぎり), a rice ball in a seaweed coat. The game is at https://lossofgenerality.github.io/ccn-pyon/.

This folder holds 91 images:

1. **`figures/`**: 40 phone screens, and 4 pages of the notebook Pyon Codexplained (`nb-…`).
2. **`keys/`**: 46 pictures, 29 of them the game's keys and 17 emoji.
3. **`ccn-brand-stacked.png`**: the Computational Classnotes logo.

**To see each image with its explanation underneath,** open `IMAGES-catalogue.pdf`.

**How the screens were made.** Every phone screen was taken on 2 December 2026 from the live game, at a phone's size (390 × 844 points, at twice that in pixels). The game was playing the answers that PyonKernel in the CCN Cloud had returned for each story at 05:58 UTC. So each screen shows what the real kernel answered, not the game's offline reader.

**File names.** In `exN-TTTTT.jpg`, `exN` is the story (paper, §5) and `TTTTT` is how many milliseconds after ▶ the screen was taken.

**The again key.** The screens were taken before the again key was redrawn, so they show its old white loop. `keys/again.png` is the new key: a dark green loop with its arrowhead over a lit bulb.

---

## 1. The game's screens (`figures/u-…`)

| File | What it shows | In the paper |
|---|---|---|
| `u-home.jpg` | The first screen of the game. At the top is the stage with Mochi (left) and Onigiri (right). In the middle is the strip, the story being written: the start flag, six places for keys, Undo and Play. At the bottom are the three tabs and the tricks keypad. | Figure 2a |
| `u-grid-mochi.jpg` | The square tab: the four arrows, the three keys for who acts (Mochi, Onigiri, both), the new-line key and the counters. | Figure 2b |
| `u-lamps.jpg` | The lamps tab: the three lit lamps (near, wall, home), the dice, the three dark lamps, ×0, again, ×2, ×3 and stop. | Figure 2c |
| `u-grid-onigiri.jpg` | Onigiri chosen on the square tab: the line begins with Onigiri, and the first tab shows Onigiri's face. | Figure 3a |
| `u-tricks-onigiri.jpg` | The tricks keypad once Onigiri is chosen: every key shows Onigiri jumping, running, flipping and napping. | Figure 3b |
| `u-tricks-both.jpg` | A second line that begins with *both*: the keys and the tab show the two friends together. | Figure 3c |
| `u-help.jpg` | The legend (the ? button): every key and what it does. | Figure 4a |
| `u-corner.jpg` | The grown-ups' corner, opened by holding ⚙ for a second: the release notice and the two promises (no messages; nothing shown but Pyon). | Figure 4b |
| `u-corner2.jpg` | Lower in the corner: the story as Pyon text, exactly what is sent to the CCN Cloud, a box for typed phrases, and the choice of reader. | Figure 4c |
| `u-install.jpg` | Installing Pyon, on a browser that makes no offer of its own: the steps for the device. | Figure 5f |

## 2. The welcome page for children and parents (`figures/w-…`)

| File | What it shows | In the paper |
|---|---|---|
| `w-top.jpg` | The top of the welcome page: Play, Install and Update, and the two promises, which flash. | Figure 5a |
| `w-children.jpg` | For children: tap a key, add more, press ▶. | Figure 5b |
| `w-try.jpg` | Stories to try, each with a *Try it* button that opens the game and plays it. | Figure 5c |
| `w-again.jpg` | Again and again: four loop stories, among them the dizzy ceiling. | Figure 5d |
| `w-parents.jpg` | For parents and teachers: sit beside your child; only Pyon; nothing kept. | Figure 5e |
| `w-friends.jpg` | Meet the friends: Mochi and Onigiri in many poses. | not used |

## 3. The five stories, played (`figures/ex…` and `figures/both-…`)

| File | Story | What it shows | In the paper |
|---|---|---|---|
| `ex1-00900.jpg` | ⚑ ×2 jump にゃ ; ×0 nap ; | Round "one" begins. | Figure 7a |
| `ex1-01800.jpg` | the same | Mochi jumps: ぴょん! | Figure 7b |
| `ex1-02700.jpg` | the same | Round "two". | Figure 7c |
| `ex1-09500.jpg` | the same | Done. Line 2, multiplied by zero, is faded in the strip. | Figure 7d |
| `ex2-01800.jpg` | ⚑ Mochi → → ; Onigiri ↑ ↑ ; | Mochi has walked two squares right. | Figure 8a |
| `ex2-02700.jpg` | the same | Onigiri goes up. | Figure 8b |
| `ex2-05000.jpg` | the same | Done; paw prints remain. The keypad shows Onigiri, who acts on the last line. | Figure 8c |
| `both-01800.jpg` | ⚑ both ↑ ↑ ; | The two friends move up together. | Figure 8d |
| `both-07000.jpg` | the same | Both, after two steps up. | Figure 11d |
| `ex3a-01800.jpg` | ⚑ Mochi → ; near にゃ ; far nap ; | One step right: the bubble shows 💡 = 0, since Mochi is not beside Onigiri. | Figure 9a |
| `ex3a-02700.jpg` | the same | The dark lamp reads 🌑 = 1. | Figure 9b |
| `ex3a-03600.jpg` | the same | So the nap happens. | Figure 9c |
| `ex3b-01800.jpg` | ⚑ Mochi → → ; near にゃ ; far nap ; | Two steps right: 💡 = 1, Mochi is beside Onigiri. | Figure 9d |
| `ex3b-03600.jpg` | the same | The dark lamp reads 🌑 = 0. | Figure 9e |
| `ex3b-05000.jpg` | the same | So にゃ happens: わーい! | Figure 9f |
| `ex4-00900.jpg` | ⚑ 🎲 heart ; | The dice came up 1. | Figure 10a |
| `ex4-01800.jpg` | the same | So Mochi shows the heart. | Figure 10b |
| `ex5a-01800.jpg` | ⚑ again middle → ; (while not at a wall, walk right) | The dark wall lamp reads 🌑 = 1. | Figure 10c |
| `ex5a-03600.jpg` | the same | Round "two". | Figure 10d |
| `ex5a-05000.jpg` | the same | Round "four". | Figure 10e |
| `ex5a-07000.jpg` | the same | At the right wall: the loop stopped by itself after four rounds. | Figure 10f |
| `ex5b-00900.jpg` | ⚑ again home にゃ ; (while at home, say にゃ) | 💡 = 1: Mochi is at home. | Figure 11a |
| `ex5b-02700.jpg` | the same | Round "two": にゃ does not move Mochi, so home stays lit. | Figure 11b |
| `ex5b-15000.jpg` | the same | The ceiling: after nine rounds the loop stops and Mochi is dizzy (💫 9!). | Figure 11c |

## 3b. The notebook (`figures/nb-…`)

These are pages printed from the notebook *Pyon Codexplained* (`notebooks/Pyon-Codexplained.pdf`), added on 3 December 2026.

| File | What it shows | In the paper |
|---|---|---|
| `nb-01.jpg` | The notebook's opening: the CCN logo, the title, and the line "codexplain: code explain, as in explain something by its construction code." | Figure 12a |
| `nb-08.jpg` | `lampValue`, the kernel's own code, and the table of lamp readings it gives. | Figure 12b |
| `nb-15.jpg` | Writing your own story and playing it step by step on the square. | Figure 12c |
| `nb-18.jpg` | The live kernel compared, read only: all six stories agree. | Figure 12d |

## 4. The keys (`keys/`)

These are the game's keys, drawn from the page's own pictures, with stronger colour and a thin outline so that they read inside a sentence. They are used in the text, in the story lines and in Figure 1 and Table 1.

| File | Key | What it does |
|---|---|---|
| `jump.png`, `run.png`, `flip.png`, `nap.png` | jump, run, flip, nap | moves on the spot (blue) |
| `nya.png`, `note.png`, `heart.png`, `surprise.png` | にゃ, sing, heart, wow | speech and feeling (pink) |
| `wait.png`, `twice.png`, `thrice.png`, `stop.png` | wait, ×2, ×3, stop | time and counting (orange); stop is the page's own button |
| `up.png`, `down.png`, `left.png`, `right.png` | the four arrows | move one square on the grid |
| `mochi.png`, `onigiri.png`, `both.png` | who acts | Mochi, Onigiri or both do this line and the lines after it (green) |
| `newline.png` | new line | ends a line (the ;) |
| `lamp-near.png`, `lamp-wall.png`, `lamp-home.png` | near, wall, home | lit lamps: 1 when true on the stage, 0 when not (yellow) |
| `dark-near.png`, `dark-wall.png`, `dark-home.png` | far, middle, away | dark lamps: 1 − the lamp, the "otherwise" (grey) |
| `dice.png` | dice | 1 or 0 by chance |
| `zero.png` | ×0 | makes the line vanish |
| `again.png` | again | repeats the line while its lamps stay lit, at most nine rounds: a loop arrow around a lit bulb (green) |

The emoji (`keys/emo-…`) are the few signs the text uses beside the keys. Most were drawn from the Noto Color Emoji font; `emo-jumpa.png` was drawn as a text arrow:

| File | Sign | Meaning in the paper |
|---|---|---|
| `emo-flag.png` | ⚑ | the start of a story |
| `emo-play.png` | ▶ | Play |
| `emo-jumpa.png` | ⤴ | the stand-in for jump in the kernel's answers |
| `emo-speech.png` | 💬 | the stand-in for にゃ |
| `emo-zzz.png` | 💤 | the stand-in for nap |
| `emo-heart.png` | ❤️ | heart |
| `emo-bulb.png` | 💡 | a lit lamp, in the play bubble and the answers |
| `emo-moon.png` | 🌑 | a dark lamp |
| `emo-dice.png` | 🎲 | the dice |
| `emo-again.png` | 🔁 | again, in the kernel's answers |
| `emo-dizzy.png` | 💫 | dizzy, at the ceiling of nine rounds |
| `emo-phone.png` | 📱 | the page read the story itself (offline) |
| `emo-help.png` | ❓ | the legend |
| `emo-wave.png` | 👋 | the welcome page |
| `emo-down.png` | ⬇️ | Install |
| `emo-update.png` | ↻ | Update |
| `emo-gear.png` | ⚙️ | the grown-ups' corner (hold for a second) |

## 5. The logo

`ccn-brand-stacked.png`, the Computational Classnotes logo, on the paper's front page at 5.6 cm wide.

---
© Computational Classnotes · CC BY-NC-SA 4.0
