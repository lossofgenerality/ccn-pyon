<img src="../art/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Pyon · ぴょん · the user guide

*Pyon 1.0a1, a preview for grown-ups · updated 2 December 2026*

By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)  
AI System Programming Laboratory

**Start here: how Pyon is installed on phones, tablets and computers, and how it is updated, is in [docs/mobile.md](mobile.md).**

## 1. What this release is

1.1. **Pyon** is a picture language in which Mochi and Onigiri, the two creatures of CCN's apps, are programmed with a keypad. A program is a story of lines; the creatures act it out on the stage.

1.2. **Pyon 1.0a1 is a preview for grown-ups:** parents, teachers and developers trying the language and telling us what they find. It is not yet released for children to use on their own: that waits for the matters in `docs/regulatory.md`, section 7, which a solicitor and the owner settle first.

1.3. **What it asks and keeps:** no name, no account, no age. Nothing is stored on the device or in the CCN Cloud. Only the story is sent, to be read by PyonKernel (section 8). Details: [privacy-and-safety.md](privacy-and-safety.md).

1.4. **Address:** https://lossofgenerality.github.io/ccn-pyon/ · **the welcome page,** with simple steps for children and parents and many pictures of Mochi and Onigiri: https://lossofgenerality.github.io/ccn-pyon/welcome.html

<img src="screenshots/welcome-phone.png" alt="The welcome page on a phone" width="260">

## 2. The screen

<img src="screenshots/iphone.png" alt="Pyon on a phone" width="260">

2.1. **The stage,** at the top: Mochi (cream, round) and Onigiri (the rice ball), and the square when the story has arrows. It has nothing else on it, so the square is as large as it can be.

2.2. **The story strip,** in the middle: up to four lines, each of up to six tiles, beginning with the green ⚑. The line with a coloured edge is the current one: new tiles go there. **↺** takes back the last thing done; **▶** plays the story, and while playing it is **■**, which stops.

2.3. **The keypad,** at the bottom: twelve keys in three rows, and three tabs above it that swap it. Beside the tabs are five small round buttons: **?** (what every key does), **👋** (the welcome page), **⬇** (install), **↻** (update) and **⚙** (held for a second: the grown-ups' corner). The tabs:

2.3.1. **tricks** (the cat tab): jump, run, flip, nap; nya, sing, heart, surprise; wait, two times, three times, stop;

2.3.2. **the square** (the grid tab): the four arrows; who acts (Mochi, Onigiri, both) and a new line; wait, two times, three times and stop;

2.3.3. **the lamps** (the light-bulb tab): near, wall and home, lit, and the dice; near, wall and home, dark, and zero; wait, two times, three times and stop.

2.4. **The keys show who acts** (owner, 2 December 2026, 02:11): on a line that belongs to Onigiri, the trick keys (jump, run, flip, nap, stop) and the line's tiles show Onigiri; on a line for both, they show the two together; on Mochi's line, Mochi. Tapping a line in the strip makes it the current one, and the keys change with it.

2.4a. **Every key answers at once:** tapped, the creature does it on the stage and its tile appears in the strip. Held, a key says its name aloud without being pressed. The full table of keys is [legend.md](legend.md), and the same is shown by **?**.

## 3. A first story

3.1. Tap **jump**, then **nya**. The strip reads ⚑ ⤴ 💬. Tap **▶**: Mochi jumps and says にゃ.

3.2. Tap **two times** in front: the strip reads ⚑ ×2 ⤴ 💬, and ▶ plays the whole line twice.

3.3. Tap **↺** to take back the last tile; tap a tile in the strip to see that one move once.

## 4. The rules of the language

4.1. **A story is lines,** read from the top; a line is read left to right: who acts, then lamps and numbers, then moves.

4.2. **Every number multiplies the whole line.** No number means once; ×2 twice; ×3 three times; numbers together multiply (×2 ×3 is six times). At most nine times.

4.3. **Zero makes a line vanish:** a line multiplied by 0 is not done at all. This is Pyon's *if*: there is no other.

4.4. **The dice 🎲** is 1 or 0 by chance, drawn when the line's turn comes: the line happens about half the times the story is played.

4.5. **A lamp is a number that looks at the stage,** 1 when lit and 0 when dark, read when the line's turn comes:

4.5.1. **near:** Mochi and Onigiri side by side, or on one square;

4.5.2. **wall:** the one acting stands at a wall of the square;

4.5.3. **home:** the one acting is on its home square, where it began.

4.5a. **Again 🔁** (on the lamps tab): the line is done again and again while its lamps are lit, read after each round: *again 🌑wall →* walks until a wall. A number in the line caps the rounds (*again ×3*); otherwise at most 9, and if the lamps are still lit then, the one acting is dizzy (💫 9!).

4.6. **A dark lamp** (the moon) is the opposite: 1 − *c*, lit when the lamp would be dark. *Near nya* and *dark-near nap* together make an *otherwise*: one or the other happens, never both.

4.7. **Who acts:** a line may begin with Mochi, Onigiri or both; a line without one keeps the one before (Mochi at first). **To move Onigiri:** open the grid tab, tap **Onigiri**, then the arrows. **To move both together:** tap **both**, then the arrows. To move them one after the other, use two lines: *Mochi → →* ; (new line) *Onigiri ↑ ↑*.

4.8. **The square:** when a story has arrows, the stage becomes a 6 × 6 grid (8 × 8 in the corner's settings). Each arrow moves one square, leaving a paw print; at a wall the creature squishes and stays.

4.9. **Limits,** so that every story ends: four lines in the strip; six tiles a line; nine times a line. PyonKernel reads up to twelve lines and plays up to eighty steps of typed phrases.

## 5. Stories to try

| Story | What happens |
|---|---|
| ⚑ ×3 ⤴ | Mochi jumps three times. |
| ⚑ Mochi → → ; 💡near 💬 | Mochi walks two squares right; if Onigiri is then beside her, she says にゃ. |
| ⚑ Mochi → → ; 💡near 💬 ; 🌑near 💤 | The same, and otherwise she naps. |
| ⚑ 🎲 ❤ | A heart, about half the time. |
| ⚑ Onigiri 💡home ⤴ | Onigiri jumps only while still at home. |
| ⚑ 0 ♪ | Nothing at all: the line vanishes. |
| ⚑ 🔁 🌑wall → | Mochi walks right until she reaches the wall. |
| ⚑ Onigiri 🔁 🌑near ← | Onigiri walks left until it is beside Mochi. |

## 6. The grown-ups' corner (hold ⚙)

<img src="screenshots/corner-phone.png" alt="The grown-ups' corner" width="260">

6.1. **The preview notice,** and the **Update** button with the version, build and date (see [mobile.md](mobile.md), section 4).

6.2. **Language** (English or 日本語) for the names said aloud; **Sounds** on or off.

6.3. **Keys a row:** four (about 1.4 cm a key on a phone; the default) or three (larger, but may need scrolling).

6.4. **The square:** 6 × 6 or 8 × 8.

6.5. **The strip, in Pyon text,** and **what is sent to the CCN Cloud:** the story as text, as Pyon's code points (U+E100 to U+E1FF), and the starting squares.

6.6. **Try phrases:** type lines, each ending with ;, in Pyon's symbols or in loose words, English or Japanese (*Mochi ×3 →; near nya; Onigiri home jump;*); **▶ Try them** plays them. Words Pyon does not know are named in the notes and left out.

6.7. **Read by:** the CCN Cloud (PyonKernel, the default) or this page. Both follow the same rules. When the CCN Cloud does not answer, for example offline, the page reads the story itself and says so in the notes.

## 7. When something goes wrong

7.1. **Mochi shows 📱 before playing:** the CCN Cloud did not answer, and the page read the story itself. Nothing is lost; the corner's notes say why.

7.2. **A key does nothing and the strip shakes:** the line is full (six tiles), the story is full (four lines), or the line would be done more than nine times.

7.3. **An old version seems to be running:** tap the round **↻** beside the keypad's tabs (online).

7.4. **No sound:** check *Sounds* in the corner, and the phone's silent switch; names are said by the device's own speech voice.

## 8. What PyonKernel is

8.1. PyonKernel is Pyon's grammar in the CCN Cloud, at https://www.wolframcloud.com/obj/ccn/PyonKernel. It reads a story and returns its lines and steps; it stores nothing and needs no key. Its calls are documented in [api.md](api.md).

## 9. Not yet in this release

9.1. **Saving programs** (program spaces, and every program as a CCN Cloud object at *group/user/program_id*): waiting for the path scheme (design, sections 21 and 22).

9.2. **The "again" marker** (lamps read at every round, a while loop), eggs and swarms, free form read by our own small nets: in `docs/plan.md`.

---
© Computational Classnotes · CC BY-NC-SA 4.0
