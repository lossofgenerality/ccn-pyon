# Pyon · The legend of the keys

*What every key does, on the three keypads of the Pyon page (design, sections 14, 19 and 20). Generated 2 December 2026, 02:44 UTC by `tools/legend.py` from the page's own table of keys, so that it always agrees with the page, whose ? button shows the same legend.*

*By Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory*

© Computational Classnotes · CC BY-NC-SA 4.0

## 1. Tricks, the first tab

| Key | Name | Stand-in · code point | What it does |
|---|---|---|---|
| <img src="legend/jump.svg" width="48" alt="jump"> | **jump** · ジャンプ | `⤴` · U+E110 | Jumps once, on the spot. |
| <img src="legend/run.svg" width="48" alt="run"> | **run** · はしる | `🏃` · U+E111 | Runs a little way and back. |
| <img src="legend/flip.svg" width="48" alt="flip"> | **flip** · くるん | `↻` · U+E112 | Jumps and turns a somersault, then is a little dizzy. |
| <img src="legend/nap.svg" width="48" alt="nap"> | **nap** · おひるね | `💤` · U+E113 | Takes a short nap: z z z. |
| <img src="legend/nya.svg" width="48" alt="nya"> | **nya** · にゃ | `💬` · U+E120 | Says にゃ! |
| <img src="legend/note.svg" width="48" alt="sing"> | **sing** · うた | `♪` · U+E121 | Sings a little tune: ♪ ♫. |
| <img src="legend/heart.svg" width="48" alt="heart"> | **heart** · ハート | `❤` · U+E122 | Shows a heart: ❤. |
| <img src="legend/surprise.svg" width="48" alt="surprise"> | **surprise** · びっくり | `❗` · U+E123 | Looks surprised: ! |
| <img src="legend/wait.svg" width="48" alt="wait"> | **wait** · まって | `⏳` · U+E130 | Waits a moment. |
| <img src="legend/twice.svg" width="48" alt="two times"> | **two times** · にかい | `×2` · U+E131 | Does the whole line two times: a number in front of the line. |
| <img src="legend/thrice.svg" width="48" alt="three times"> | **three times** · さんかい | `×3` · U+E132 | Does the whole line three times: a number in front of the line. |
| <img src="legend/stop.svg" width="48" alt="stop"> | **stop** · ストップ | `🛑` · U+E133 | Stops everything at once; puts no tile in the strip. |

## 2. The square, the second tab

| Key | Name | Stand-in · code point | What it does |
|---|---|---|---|
| <img src="legend/up.svg" width="48" alt="up"> | **up** · うえ | `↑` · U+E114 | Moves one square up, leaving a paw print; at a wall it squishes and stays. |
| <img src="legend/down.svg" width="48" alt="down"> | **down** · した | `↓` · U+E115 | Moves one square down, leaving a paw print; at a wall it squishes and stays. |
| <img src="legend/left.svg" width="48" alt="left"> | **left** · ひだり | `←` · U+E116 | Moves one square left, leaving a paw print; at a wall it squishes and stays. |
| <img src="legend/right.svg" width="48" alt="right"> | **right** · みぎ | `→` · U+E117 | Moves one square right, leaving a paw print; at a wall it squishes and stays. |
| <img src="legend/mochi.svg" width="48" alt="Mochi"> | **Mochi** · もち | `Mochi` · U+E140 | Who acts: Mochi does this line, and the lines after it, until another who. |
| <img src="legend/onigiri.svg" width="48" alt="Onigiri"> | **Onigiri** · おにぎり | `Onigiri` · U+E141 | Who acts: Onigiri does this line, and the lines after it, until another who. |
| <img src="legend/both.svg" width="48" alt="both"> | **both** · ふたり | `both` · U+E142 | Who acts: Mochi and Onigiri do this line together, and the lines after it. |
| <img src="legend/newline.svg" width="48" alt="new line"> | **new line** · つぎ | `;` · U+003B | Starts a new line in the strip, under this one (up to four lines). |
| <img src="legend/wait.svg" width="48" alt="wait"> | **wait** · まって | `⏳` · U+E130 | Waits a moment. |
| <img src="legend/twice.svg" width="48" alt="two times"> | **two times** · にかい | `×2` · U+E131 | Does the whole line two times: a number in front of the line. |
| <img src="legend/thrice.svg" width="48" alt="three times"> | **three times** · さんかい | `×3` · U+E132 | Does the whole line three times: a number in front of the line. |
| <img src="legend/stop.svg" width="48" alt="stop"> | **stop** · ストップ | `🛑` · U+E133 | Stops everything at once; puts no tile in the strip. |

## 3. The lamps, the third tab

| Key | Name | Stand-in · code point | What it does |
|---|---|---|---|
| <img src="legend/lamp-near.svg" width="48" alt="near"> | **near** · となり | `💡near` · U+E150 | A lamp: 1 when Mochi and Onigiri are side by side or on one square, otherwise 0. The line happens that many times. |
| <img src="legend/lamp-wall.svg" width="48" alt="at the wall"> | **at the wall** · かべ | `💡wall` · U+E151 | A lamp: 1 when the one acting stands against a wall, otherwise 0. |
| <img src="legend/lamp-home.svg" width="48" alt="at home"> | **at home** · おうち | `💡home` · U+E152 | A lamp: 1 when the one acting is on its home square, otherwise 0. |
| <img src="legend/dice.svg" width="48" alt="sometimes"> | **sometimes** · ときどき | `🎲` · U+E153 | The dice: 1 half the time, 0 the other half. |
| <img src="legend/dark-near.svg" width="48" alt="far"> | **far** · とおい | `🌑near` · U+E158 | A dark lamp, 1 − near: 1 when Mochi and Onigiri are apart, otherwise 0. |
| <img src="legend/dark-wall.svg" width="48" alt="in the middle"> | **in the middle** · まんなか | `🌑wall` · U+E159 | A dark lamp, 1 − wall: 1 when the one acting is away from the walls, otherwise 0. |
| <img src="legend/dark-home.svg" width="48" alt="away"> | **away** · おでかけ | `🌑home` · U+E15A | A dark lamp, 1 − home: 1 when the one acting is away from its home square, otherwise 0. |
| <img src="legend/zero.svg" width="48" alt="never"> | **never** · ゼロ | `0` · U+0030 | ×0: the line never happens; it is switched off. |
| <img src="legend/again.svg" width="48" alt="again"> | **again** · もういちど | `🔁` · U+E154 | Again: the line is done again and again while its lamps are lit, read after each round (a while loop). At most 9 rounds, or the number in the line. |
| <img src="legend/twice.svg" width="48" alt="two times"> | **two times** · にかい | `×2` · U+E131 | Does the whole line two times: a number in front of the line. |
| <img src="legend/thrice.svg" width="48" alt="three times"> | **three times** · さんかい | `×3` · U+E132 | Does the whole line three times: a number in front of the line. |
| <img src="legend/stop.svg" width="48" alt="stop"> | **stop** · ストップ | `🛑` · U+E133 | Stops everything at once; puts no tile in the strip. |

## 4. The program space, the fourth tab

*A shared box of nine slots in the Wolfram Cloud, made by a grown-up and opened in the grown-ups' corner by its code, or by a link ending in #code; nothing is kept on the device (design, section 21).*

| Key | Name | What it does |
|---|---|---|
| <img src="legend/slot.svg" width="48" alt="a slot, 1 to 9"> | **a slot, 1 to 9** | Tap: the program kept in this slot comes back into the strip. Its picture is the program's first move. |
| <img src="legend/save.svg" width="48" alt="put away"> | **put away** | Tap it, then a slot: the strip is kept in that slot of the program space, in the Wolfram Cloud. |
| <img src="legend/clear.svg" width="48" alt="clear"> | **clear** | Tap it, then a slot: that slot is emptied. |

## 5. The strip and the controls

| Control | What it does |
|---|---|
| ⚑ start | The beginning of the story: the first line starts here (U+E101). |
| ▶ play | Sends the story to the Wolfram Cloud (PyonKernel) as Pyon's code points and plays what comes back; while playing it shows ■, which stops. |
| ↺ undo | Takes back the last thing done; on the square the creatures go home and the strip's arrows are walked again, so an empty strip leaves an empty board. |
| ? legend | Shows this legend in the page. |
| ⚙ grown-ups' corner | Held for a second: language, sounds, keys a row, the size of the square, the Pyon text and what is sent, phrases, and who reads them (the Cloud or the page). |
| holding a key | Says the key's name aloud, in English or Japanese, without pressing it. |
| tapping a line or a tile | A line tapped becomes the current one; a tile tapped does its move once. |
| the tabs | Swap the keypads: tricks, the square, the lamps. Every keypad has twelve keys, four a row. |

## 6. How the keys combine

6.1. **A line** is read left to right: who acts, then its lamps and numbers, then its moves, ending with a semicolon (the new-line key).

6.2. **Every number in a line multiplies the whole line,** lamps included: ×2 · 💡near · jump is "jump twice when near, never when apart". No number is once; 0 makes the line vanish. There is no if and there are no brackets (patterns, P1 to P5, P17).

6.3. **Who acts** holds for its line and the lines after it, until another who; Mochi at first.

© Computational Classnotes · CC BY-NC-SA 4.0
