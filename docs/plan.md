# Pyon · The next plans

*Written 28 November 2026, 04:05, at the owner's request: "make the next plans". By Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory*

*Where things stand: the keypad page is live on GitHub Pages (four keys a row, in three rows), and PyonKernel is live in the Wolfram Cloud; ▶ and the grown-ups' phrases are read by it (design, section 18). Each step below is small, because the grammar is small (patterns, P17).*

© Computational Classnotes · CC BY-NC-SA 4.0

## 1. The order of work

| Step | What | Needs from the owner first | Size |
|---|---|---|---|
| 1 | Who acts: Mochi, Onigiri or both | nothing | **done, 04:20** (design, section 19) |
| 2 | More than one line: a story of strips | nothing | **done, 04:20** (design, section 19) |
| 2a | The square: a geometrical space, with a second keypad | nothing | **done, 04:20** (owner, 04:07; design, section 19) |
| 3 | The lamps 💡 and 🌑 | what lights a lamp, and when it is read | **done, 04:55:** canned booleans near, wall, home and the dice, read at the line's turn (design, section 20) |
| 4 | The glyphs still to draw | the owner's shapes, or leave to draw | one session |
| 5 | Our own tiny net for loose words | the labels and the size of the first net | two or three sessions |
| 6 | One engine for many grammars | the decision on the free-form upgrade | to be scoped together |
| 7 | The deployer | whether to change the rule on Cloud writes | design first, then one session |
| 8 | Before any child uses it | the solicitor and the owner | not ours to do alone |

## 2. The steps

1. **Who acts.** A "who" tile at the head of a line: Mochi, Onigiri or both, on the code points already reserved (U+E140 to U+E142). Three small keys above the keypad, or a tap on the creature itself, which also gives the tap trigger (U+E100). PyonKernel learns the three symbols and returns a "who" with each line; Onigiri gets the same moves as Mochi.
2. **A story of strips.** The strip grows to two or three lines, one under another, each with its own numbers in front; ▶ plays them in order, as the phrases already do. Still no brackets: one line, one strip (patterns, P5).
3. **The lamps.** 💡 is a number, 1 or 0, in front of a line; 🌑 is 1 − *c*. To decide first (design, section 16.7):
   3.1. **What can light a lamp.** A proposal for children of 6: Mochi near Onigiri; a finger on the stage; night (the page's clock); the dice. Each is a picture on the lamp key.
   3.2. **When it is read.** A proposal: when the line's turn comes, so that a child sees the lamp change as the creatures move.
   3.3. **Where it is read.** The page knows where the creatures and the finger are, the Cloud does not; so the page sends the lamps' values with the text, and the Cloud does the multiplying, as it does now.
4. **The glyphs still to draw.** The tap, the start flag, Mochi, Onigiri and both, the two lamps, and a friendlier sign than ⊗ for "a number times a line". In the kawaii style of the twelve keys, as SVG, so that each stays crisp at any size (design, section 15).
5. **Our own tiny net** (design, section 17). The first net labels each word of a loose phrase as a move, a number, a who, a lamp or filler. Its training data is written by PyonKernel's own alphabet table: thousands of phrases with synonyms, filler and misspellings. It is trained in the Wolfram Cloud in seconds, with the same net in Python, after SubjectNet. The exact grammar still checks every proposal, and the child confirms it as tiles (patterns, P16). "Teach Mochi a new word" follows from it.
6. **One engine for many grammars** (patterns, P17). PyonKernel's reading loop, with the alphabet as data, could serve the free-form language's other grammars: one engine, one table each, one Cloud object each. This is the starting point offered for the upgrade of the free-form language the owner planned before the end of 2026; its scope is to be discussed first.
7. **The deployer.** A written design for `ff_deployer.nb` (a list of repositories and Cloud paths kept by the owner, a pass key in the Cloud, never deleting, every deployment journalled and checked by ping), for the owner to accept or refuse before anything is built.
8. **Before any child uses Pyon:** the regulatory document's section 7, with the solicitor: children's consent, Wolfram as a processor, keeping and deleting, and the notices in plain words. Until then Pyon is for the owner and the team.

## 3. Decisions waiting for the owner

1. What lights a lamp, and when it is read (step 3).
2. The shapes of the glyphs, or leave for us to draw them (step 4).
3. The labels and size of the first tiny net (step 5).
4. Whether to begin the free-form upgrade from one engine (step 6).
5. Whether to have the deployer, and so change the rule on Cloud writes (step 7).
6. Still open from before: the spelling of Pyon, and the eight questions of the design's section 13.

## 4. Proposed for the next session

Steps 1, 2 and the square were done on the night itself (design, section 19). Next: the lamps, once the owner has decided what lights them, since on the square "Mochi near Onigiri" and "at the wall" become natural lamps.

## 5. Ideas of the morning of 28 November, for the next sessions

1. **A lamp read at every round: a while** (owner, 05:56: "we need a marker of some kind to make them apply at every line execution and that becomes a While loop with certain conditions"). A proposal: a marker tile, "again" (🔁, a code point of its own), at the head of a line; the line's lamps are then read before every round, not once, and the line goes on while they are lit, at most nine rounds (or the safety limit) so that it always ends. For example `🔁 🌑wall ←;`: Mochi walks left until she reaches the wall. Still no brackets and no if: the lamp is still a number, read again each time. To settle: the marker's picture, and whether the numbers in front then mean the most rounds allowed.
2. **An external program viewer** (owner, 05:58): a stand-alone single page, a large tiled 2D space, the big brother of the phone's little square, with an input box on top that takes a path such as `group/user/program_id`, as the owner keeps his Unity games in the Wolfram Cloud (05:59). Settled in part (06:00 to 06:05): every program is its own Cloud object, at `<group>/<user>/<program_id>`, such as `>12/noor/spiral_1` (design, section 22; patterns, P18); more details to come from the owner.
3. **The blockchain option** for intellectual property: who made which program (owner, 05:51).
4. **The creatures multiply, or lay eggs** (owner, 06:10: "they can multiply or lay eggs"). A first idea: a new key, the egg 🥚, a move like the others: the one acting lays an egg on its square; a few steps later it hatches into a little Mochi or Onigiri, which then obeys the lines as "the little ones". `×3 🥚` lays three eggs, by the same numbers in front of a line. A limit of, say, twelve creatures on the square keeps every program finite and the screen readable.
5. **Swarm movement, later** (owner, 06:10: "add swarm movement so they move as groups"). A first idea: a who-tile for "all", so that one line moves the whole flock at once (↑ for everyone); then, later, flocking: each little one follows its neighbours (keep close, do not collide, go the same way), so that a group moves as one, as birds and fish do, with only a few simple rules, a fine first lesson in how many simple parts make one behaviour.

© Computational Classnotes · CC BY-NC-SA 4.0
