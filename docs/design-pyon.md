# Pyon, a language for children to program Mochi and Onigiri

*Written 27 November 2026. By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)*
*AI System Programming Laboratory*
*Moved from GitHub ccn-voices to GitHub ccn-pyon on 28 November 2026; section 14, the talks of 28 November, added.*

A design, not yet built: a programming language so simple that a child can teach Mochi and Onigiri new tricks, by snapping picture blocks together or by writing in their own words. Task 1 of the owner's two tasks of 27 November 2026, 06:35. This is the "monster programming language" of the TODO list, item 3 under the free-form language, aimed also at children.

© Computational Classnotes · CC BY-NC-SA 4.0

## 1. The idea

1. **Pyon** (ぴょん, the sound of a hop) is a small language for one job only: telling Mochi and Onigiri what to do.
2. **One program, three ways to see it:**
   2.1. **Blocks:** coloured picture tiles snapped together with a finger or the mouse, for the youngest;\
   2.2. **Free form:** plain words, in English or Japanese, such as "when I tap Mochi, jump twice and say にゃ!";\
   2.3. **Pyon text:** short tidy lines, for those ready to type real code.\
   Whichever way a child writes, the other two are shown at once, always in step. Writing in words and seeing the blocks appear teaches what code is.
3. **The creatures try it at once,** on the screen, so a child sees the trick the moment it is written.
4. **Nothing can go wrong outside the creatures:** a Pyon program can move them, make them speak and make their little sounds, and nothing else (section 7).

## 2. Who it is for

| Who | How they use it |
|---|---|
| children of about 6 to 8 | blocks only, with pictures and few words |
| children of about 8 to 12 | blocks and free form; reading the Pyon text |
| older children and adults | free form and Pyon text; making new creatures (section 9) |
| teachers and parents | ready-made lessons (section 10), and sharing tricks with a class |

## 3. A first look

The same trick in all three ways:

**Free form:**
> When I tap Mochi, jump twice and say "にゃ!". Sometimes do a flip too.

**Blocks:**

| Block | Colour |
|---|---|
| 👆 **when** I tap **Mochi** | yellow (when) |
| ⤴️ **jump** · **2** times | blue (move) |
| 💬 **say** にゃ! | pink (speak) |
| 🎲 **sometimes** | orange (choose) |
| ↻ **flip** | blue (move), inside "sometimes" |

**Pyon text:**
```
when tapped Mochi
  jump 2
  say "にゃ!"
  sometimes
    flip
```

## 4. What Pyon knows

### 4.1 When (events), the yellow blocks

| Block | Pyon text | Happens |
|---|---|---|
| when the page opens | `when start` | once, at the beginning |
| when I tap a creature | `when tapped Mochi` | a tap or click on it |
| when the finger or mouse comes near | `when near` | within a short distance |
| when they meet | `when meet` | Mochi and Onigiri touch |
| when it lands | `when land` | after a jump or a fall |
| when someone joins the room | `when someone joins` | in a call |
| when a message arrives | `when message` | in a call; also `when message has "hello"` |
| every few seconds | `every 5 seconds` | again and again |

### 4.2 Move, the blue blocks

`run left`, `run right`, `jump`, `jump high`, `jump onto a button`, `climb`, `flip`, `trip`, `go to the floor`, `go to the middle`, `chase friend`, `chase finger`, `run away`, `go home` (into the house), `come out`.

### 4.3 Look and speak, the pink blocks

`say "…"` (a speech bubble, up to 12 characters), `sound nya`, `sound squeak`, `sound boing`, `sound pop`, `sound yawn`, `sound purr`, `eyes happy`, `eyes sleepy`, `eyes dizzy`, `nap`, `wash`, `look around`.

### 4.4 Choose and repeat, the orange blocks

| Block | Pyon text |
|---|---|
| repeat a number of times | `repeat 3` |
| sometimes (half the time) | `sometimes` |
| rarely (one time in five) | `rarely` |
| one of these, at random | `one of` … `or` … |
| if, else | `if near` … `else` … |
| wait | `wait 2 seconds` |

### 4.5 Numbers and feelings, the green blocks

1. **Numbers:** 1 to 10 for counts; `random 1 to 5`.
2. **Feelings,** as sliders from 0 to 10, which change how a creature does everything:

   | Feeling | Low | High |
   |---|---|---|
   | `brave` | runs away early | pounces from far |
   | `sleepy` | rarely naps | naps often |
   | `speedy` | ambles | dashes |
   | `chatty` | few bubbles | many bubbles |
   | `clumsy` | lands neatly | trips and tumbles |

   For example: `Mochi brave 9`, `Onigiri sleepy 8`.
3. **Names:** `Mochi`, `Onigiri`, `both`, `friend` (the other one), `me` (the one running the trick).

## 5. Free form: writing in one's own words

1. **The child types, or says, what they want.** The page turns it into blocks and shows them straight away, so the child sees how it was understood.
2. **It is forgiving:** "jump jump", "jump two times", "hop twice" and "2回ジャンプ" are all `jump 2`. Small spelling slips are put right ("jmup" is "jump").
3. **Many words for each block,** in English and Japanese, such as:

   | Pyon | Words that mean it |
   |---|---|
   | `jump` | jump, hop, leap, bounce, ジャンプ, とぶ, ぴょん |
   | `nap` | nap, sleep, snooze, rest, ねる, おひるね |
   | `say` | say, shout, tell, write, いう |
   | `sometimes` | sometimes, maybe, now and then, ときどき |
   | `when tapped` | when I tap, when I touch, when I click, タップしたら |

4. **When something is not understood,** the page never says "error". It asks, kindly, with a choice:
   > I did not understand "dance". Did you mean: **flip**, **jump**, or **run left and right**?
   The word the child chose is remembered on that device for next time.
5. **Free form understanding works without the Internet:** a list of words and simple sentence patterns, in the page itself. An AI-model helper may help with harder sentences later (the companion design, GitHub ccn-voices `docs/design-creature-agents.md`), always showing the blocks it made for the child to accept, and marked ✨ as made by an AI-model, as the EU AI Act's transparency rules require (GitHub ccn-voices `docs/design-creature-agents.md`, section 2).

## 6. Blocks: the visual editor

1. **A tray of blocks** at the bottom, sorted by colour; **a board** above, where blocks snap together like puzzle pieces. Blocks that cannot fit do not snap, so a program is always valid.
2. **Big, round, colourful blocks** with a picture and one or two words, easy to drag with a small finger.
3. **Numbers and words** in a block are changed by tapping them: a wheel for numbers, a box for words.
4. **▶ Try it** runs the trick at once on the screen; **■ Stop** stops it. A glow runs along the block being done, so the child sees the program working step by step.
5. **Undo,** and a bin to drop blocks into.
6. **Mochi and Onigiri watch the board,** and cheer ("わーい!") when a trick works.

## 7. Safe by design

1. **Pyon can only move the creatures, make them speak and make their sounds.** It cannot reach the network, the page, the microphone, other people's screens, or anything stored on the device.
2. **A Pyon program is data, never code to the browser:** the page reads it and does each step itself. Nothing a child or anyone else writes ever becomes JavaScript.
3. **No runaway programs:** a loop without a wait gets a short pause by itself; at most a few actions a second; a trick that runs too long is stopped gently ("Mochi is tired, zzz").
4. **Kind words only:** speech bubbles are short, and pass through a list of words not allowed, in English and Japanese.
5. **Sounds stay soft:** the creatures' own six sounds only, at their usual quiet volume, and only when the page's sounds are on.
6. **The person in charge still wins:** "🏠 Quarantine" stops every trick, and the creatures never cover buttons or block taps.
7. **Another person's tricks never run by themselves** on your screen (section 8).

## 8. Saving and sharing

1. **Tricks are saved on the device,** with a name the child chooses, such as "Mochi's dizzy dance".
2. **A trick is short text,** so it can be shared as a link, or in a room's chat: "Lucia shared a trick: Mochi's dizzy dance. ▶ Try it?" It runs only when the person receiving it taps "Try it".
3. **A class gallery,** later: the teacher's room keeps the tricks of the session, and they are gone afterwards, as with everything in CCN Voices.

## 9. Making new creatures (the monster part, later)

1. **A creature maker:** pick a body (round, rice ball, star, cloud), ears, tail, eyes, colours and a voice (higher or lower), and give it a name.
2. **New creatures obey Pyon** just as Mochi and Onigiri do.
3. **Our own shapes only,** drawn by us, so that every creature is original and safe to share.

## 10. Learning step by step

| Level | What one learns | Example |
|---|---|---|
| 1 | one action | `jump` |
| 2 | order: one thing after another | `jump`, `say "やった!"`, `nap` |
| 3 | events: when something happens | `when tapped Mochi` … |
| 4 | repeating and chance | `repeat 3`, `sometimes` |
| 5 | choices | `if near` … `else` … |
| 6 | feelings and two creatures together | `Mochi brave 9`, `chase friend` |
| 7 | Pyon text, typed | the whole trick as lines |

Each level has three short challenges, such as "Make Onigiri nap when Mochi lands", with a star when done.

## 11. How it would be built (for later)

1. **The interpreter:** a small one in the page, written by us, that runs a Pyon program, held as a tree of steps, one step at a time, alongside the creatures' own physics in `web/creatures.js`. The creatures' moods become the steps Pyon can ask for.
2. **The block editor:** either our own, or Blockly (Apache License 2.0) kept on our own site, since the page allows scripts from itself only. Our own keeps the anime look and needs no outside credit.
3. **The free form reader:** a word list and sentence patterns in English and Japanese, in the page, working offline.
4. **Pyon text:** a tiny grammar, one statement a line, indented blocks, `#` for notes.
5. **The same safety tests as the rest of CCN Voices,** plus tests that no program, however strange, can do anything outside section 7.
6. **Where it lives:** a "🧩 Teach" button beside "🏠 Quarantine" opens the editor, on any screen.

## 12. Programming them from the Wolfram Cloud

The owner's note of 06:37: "We like also program these creatures from Wolfram cloud as well!"

### 12.1 The idea

1. **A Wolfram Language package,** `CCNCreatures`, speaks Pyon: each block is a Wolfram function, and a trick is a Wolfram expression.
   ```
   trick = When[Tapped[Mochi], {Jump[2], Say["にゃ!"], Sometimes[Flip[]]}];
   ```
2. **The package turns a trick into the same Pyon data** the page already reads, and checks it against section 7 before it leaves the notebook. Wolfram never sends code to the browser, only Pyon.
3. **So anything Wolfram can compute can become a trick:** a dance from a list, a path from a curve, a rhythm from a sequence.

### 12.2 What Wolfram adds

| Idea | Example |
|---|---|
| tricks from mathematics | Mochi runs along a sine wave, or the outline of a heart curve: `FollowPath[Table[{t, Sin[t]}, {t, 0, 2 Pi, Pi/8}]]` |
| tricks from data | Onigiri hops once for each day of rain in Otaru this week |
| tricks from sequences | the Fibonacci numbers as jump heights, gently capped |
| a preview in the notebook | the path drawn as a plot, and the steps as a timeline, before it is sent |
| many tricks at once | `Table` makes a choreography of 20 small variations, for a class to compare |
| teaching | a lesson in a notebook: the mathematics on one side, the creature doing it on the other |

1. **A new block, `follow path`,** lets a creature trace a list of points across the window (as fractions of its width and height, at most 50 points, at its usual speed). It is useful from blocks too, by drawing with a finger.

### 12.3 How a trick gets from the Wolfram Cloud to the creatures

1. **Deploying:** `CCNCreaturesDeploy[trick, "Mochi dizzy dance"]` saves the Pyon data as a cloud object, for example `ccn2/Creatures/mochi-dizzy-dance`, and returns its link.
2. **Loading in CCN Voices:** a member taps "🧩 Teach", then "From the Wolfram Cloud", and pastes the link; or opens `…/?trick=<the link>`.
3. **The page cannot fetch from the Wolfram Cloud itself,** since its security policy allows connections to the site alone. So the signalling service on the Mac fetches it: only from `https://www.wolframcloud.com/obj/ccn2/Creatures/`, at most 16 KB, checked as Pyon again, then passed to the page. Anything else is refused.
4. **Live, into a room:** a notebook joins a room as a text participant, as Hoshino does, and offers tricks there: "The Wolfram notebook shared a trick: Fibonacci hops. ▶ Try it?" As with all shared tricks, it runs only for those who tap "Try it".
5. **No keys travel:** a public trick is a read-only cloud object; a private one is read by the Mac with a pass key kept in `~/.ccn-voices`, under the same convention as Hoshino's (`common/cloud-keys.md` in GitHub ccn-hoshino-and-colleagues).

### 12.4 To build (for later)

1. The `CCNCreatures` package, written in a fresh notebook with the code pasted in, as the build rules require.
2. The page's "From the Wolfram Cloud" choice and `?trick=`.
3. The service's fetch, limited to that one place and checked as Pyon.
4. The `follow path` block.

## 13. Questions for the owner

1. **The name:** Pyon (ぴょん), or another?
2. **The first level to build:** blocks first, or free form first?
3. **The age to aim at first:** 6 to 8, or 8 to 12?
4. **Blocks:** our own editor, or Blockly?
5. **Languages:** English and Japanese first; which next?
6. **Sharing in rooms:** from the start, or later?
7. **The Wolfram Cloud:** a first step of tricks deployed as cloud objects and loaded by link, with live tricks in rooms later?
8. **Where `CCNCreatures` lives:** in GitHub ccn-voices, or in a repository of its own?

## 14. The talks of 28 November 2026

Decisions and points from the owner's talks with Hikari Noor Hoshino, from 00:03. No code yet, until the owner says.

### 14.1 The name and its sound

1. **ぴょん is said as one quick syllable,** "pyo", gliding *p* into *yo*, then a short humming ん held for one beat: "pyohn", never "pie-on".
2. **"It soulds nothing like its spelling"** (owner, 00:05): in English letters, "Pyon" invites "pie-on". Still to settle: keep "Pyon" with a guide to saying it, spell it otherwise ("Pyonn", "Pyohn"), or choose another name.
3. **A recording,** made with Open JTalk: `sounds/pyon-japanese.mp3`, at normal speed, slowly, then "ぴょん、ぴょん！".

### 14.2 The environment for a 6-year-old (owner, 00:09)

1. **No reading and no typing:** pictures, taps and sound do everything.
2. **One screen, three bands, no menus:** the stage on top, with Mochi and Onigiri; the story strip in the middle, up to six big picture tiles read left to right from a trigger tile (a green flag, or a hand: "when I tap Mochi"); the keypad at the bottom.
3. **A tap on a key adds its tile to the strip, and the creature does it at once;** the big green ▶ plays the whole strip, with a glow on the tile being done; ■ stops it.
4. **Counting by dots, not digits:** the creature counts aloud, いち、に、さん.
5. **A held key says its name aloud,** in English or Japanese; ↺ undoes; a tile dragged down falls into the bin.
6. **No errors:** every strip is a valid program; a finished trick earns a cheer and a sticker.
7. **First steps:** one tile; three in a row; a trigger; repeat.
8. **Not for this age:** free form typing, Pyon text, speech (it would go to outside services), and the Wolfram Cloud; those wait behind a "grown-up view".
9. **A grown-ups' corner,** opened by a long press: volume, a time limit, language, sharing.

### 14.3 The pictorial keypad (owner, 00:10 and 00:14)

1. **One grid of twelve keys, all visible at once, with no tabs:** a row of four blue moves (jump, run, flip, nap), a row of four pink sounds and bubbles (にゃ, ♪, ❤, !), and a row of four orange keys (wait, ×2, ×3, stop).
2. **Tabs only later,** for older children, when there are more than twelve keys.
3. **Built on the CCN Keypad,** GitHub ccn-keypad (a floating keypad of tabs over a grid of keys, one `PADS` table), which agents may read (owner, 00:15).

### 14.5 Larger keys, and absolutely kawaii (owner, 00:25)

1. **"Make the keys sizes larger, and images on the absolutely Kwaawii Japanese anime."**
2. **A mockup, not code:** `docs/mockups/keypad-twelve-keys.png` (and `.svg`), and `docs/mockups/keypad-on-a-phone.png`.
   2.1. Big, glossy, rounded keys in three pastel rows: blue for moves, pink for sounds and bubbles, orange for wait and repeat.
   2.2. **Mochi stars in the four move keys:** jumping with a happy face, running with speed lines, flipping with dizzy eyes, napping under a moon.
   2.3. **Pink:** a cat-eared speech bubble with a paw (にゃ), two smiling musical notes (♪), a blushing heart (❤), and a burst of surprise (!).
   2.4. **Orange:** an hourglass with a little face (wait), two and three paw prints (×2, ×3), and **Onigiri with a tiny stop sign** (stop).
3. **Size:** four keys a row on a phone come to about 86 points, about 1.4 cm on an iPhone, double the 44 points Apple advises as the least for adults. Three a row, in four rows, would give about 115 points, about 1.8 cm. **Decided: four a row, in three rows** (owner, 28 November 2026, 03:54, after trying both on his phones: three a row "is too large on my phone screens and requires a bit of scrolling").
4. **Original drawings,** in the style of Mochi and Onigiri; no known character.

### 14.4 The display, the important part (owner, 00:15)

1. **"The display where the keys pressed something happens on the display":** every key pressed shows its effect on the display at once. In Pyon, the creature acts on the stage the moment the key is tapped, and its tile appears in the story strip.
2. **The nearest model** is the CCN Fugue Composer's subject editor (GitHub ccn-fugue-composer, `ui/fugue-composer-ui_v004.html`, section 1), itself made from the CCN Keypad: keys for note lengths and ornaments and an on-screen piano; each key puts its note at once on a staff and in a line of text, the three kept in step; a drag across the keys plays a run. For Pyon, that is keypad, stage and Pyon text.
3. **The Fugue Composer is read only:** "do not modify fugue composer" (owner, 00:18). Its ideas are borrowed; its code is never changed.

## 15. The symbols list

*The owner, 28 November 2026, 01:00 to 01:03, by voice: Pyon is part of the free-form language; its symbols are a glyph alphabet of our own, not emojis, which "when you blow them up … look very ugly"; each symbol is "a Unicode key that is mapped to a graphical object on your editor, but what you're sending to Wolfram is … the Unicode"; "put it under the symbols list".*

### 15.1 How it works

1. **Pyon is one grammar of the free-form language.** The free-form language has a hundred or more grammars, each in its own Wolfram Cloud object with its own memory. Pyon is one more of them.
2. **A statement runs up to its semicolon.** The Cloud reads each line, recognises which grammar it belongs to, parses it, and turns it into Wolfram calls; the result comes back as JSON for the display.
3. **Each symbol is a Unicode code point,** and nothing more, in what is sent: the page sends plain text to the Wolfram Cloud, as the free-form language already does with 🔐, 🔑, 🗝 and ⭔.
4. **The editor draws each code point as a picture of our own:** a glyph, or even a large image, crisp at any size, in the kawaii style of the mockups. The child sees the picture; Wolfram receives the code point.
5. **Our own code points** come from Unicode's Private Use Area (U+E000 to U+F8FF), which Unicode leaves free for exactly this. Pyon takes the block **U+E100 to U+E1FF**; other little languages take blocks of their own.
6. **A fallback for reading and testing:** each symbol also has a stand-in, an ordinary emoji or word, used in documents, on pages without the pictures, and in tests.
7. **Each little language needs only a small set** of symbols, so the shapes can vary freely; the owner will say which shapes he has in mind (to come).

### 15.2 The list (a first proposal; the code points and shapes to be confirmed)

| Code point | Symbol | Stand-in | Colour | Meaning |
|---|---|---|---|---|
| U+E100 | tap | 👆 | yellow | **when** I tap … (starts a story) |
| U+E101 | start | ⚑ | yellow | **when** ▶ is pressed |
| U+E110 | jump | ⤴ | blue | jump |
| U+E111 | run | 🏃 | blue | run |
| U+E112 | flip | ↻ | blue | flip |
| U+E113 | nap | 💤 | blue | nap |
| U+E120 | nya | 💬 | pink | say にゃ |
| U+E121 | note | ♪ | pink | a little tune |
| U+E122 | heart | ❤ | pink | a heart bubble |
| U+E123 | surprise | ❗ | pink | a surprised bubble |
| U+E130 | wait | ⏳ | orange | wait |
| U+E131 | twice | ×2 | orange | repeat twice |
| U+E132 | three times | ×3 | orange | repeat three times |
| U+E133 | stop | 🛑 | orange | stop |
| U+E140 | Mochi | Mochi | | who: Mochi |
| U+E141 | Onigiri | Onigiri | | who: Onigiri |
| U+E142 | both | both | | who: both |

1. **The pictures** for the twelve keys are those of the mockup, `docs/mockups/keypad-twelve-keys.png`; the tap, start, and the three "who" symbols are still to be drawn.
2. **Numbers** stay ordinary digits (U+0030 to U+0039), drawn on the keys as dots for the youngest (section 14.2).

### 15.3 A trick, as it travels

The trick "when I tap Mochi, jump twice and say にゃ", in the free-form shape of one statement a line:

1. **What the child sees:** the tap picture, Mochi's face, the jump picture with two dots, the にゃ bubble.
2. **What the page sends** (here with the stand-ins in place of the code points): `👆 Mochi; ⤴ 2; 💬;`
3. **What is really sent:** the same line with U+E100, U+E140, U+E110, the digit 2 and U+E120, each statement ending with its semicolon.
4. **What comes back:** JSON, which the page turns into Mochi's moves on the stage.

## 16. No if, and no brackets: lines with numbers in front

*The owner, 28 November 2026, 01:04 to 01:07, by voice: most people drop out of programming because of if-else constructions, and because of brackets ("parentheses, square brackets and curly brackets … are ghastly, deadly"); "if you have a string, you multiply by zero, you get zero"; "you won't need any bracketing"; "let's just try that".*

### 16.1 The idea

1. **A program is a sum of lines.** Adding two lines means "do this, then that": the lines are joined, one after the other.
2. **A number in front of a line says how many times it happens:**
   2.1. **times 1:** the line stays as it is;
   2.2. **times 2, times 3:** the line happens twice or three times, because 2 · line = line + line. **The ×2 and ×3 keys are this multiplication,** not a separate "repeat";
   2.3. **times 0:** the line vanishes. Zero times anything is nothing, the empty line, which does nothing at all.
3. **A condition is a number, 1 or 0:** "Mochi is near" is 1 when she is near and 0 when she is not. Put in front of a line, it keeps the line or makes it vanish. **No if is needed.**
4. **"Otherwise" is one minus the condition:** if *c* is 1 or 0, then (1 − *c*) is the other. So "pounce when near, otherwise nap" is *c* · pounce + (1 − *c*) · nap: exactly one of the two survives.
5. **Chance is a number too:** "sometimes" is 1 half of the time and 0 the other half, "rarely" 1 one time in five. So `sometimes` is no longer a block with things inside it; it is a number in front of a line.
6. **So if, else, repeat and chance all become numbers in front of lines,** and a program is only lines, added up.

### 16.2 Why no brackets are needed

1. **One line is one story strip,** read left to right: the numbers in front, then the moves, ending with a semicolon. A number in front applies to the whole line, and only to it.
2. **What other languages put inside brackets goes on a line of its own.** Section 3's example, with "flip" inside "sometimes", becomes two lines:
   ```
   👆 Mochi ⤴ ⤴ 💬;
   🎲 ↻;
   ```
   (in stand-ins: when I tap Mochi, jump, jump, にゃ; sometimes, flip).
3. **Numbers in front multiply one another,** left to right: `💡 ×2 ⤴;` means "when the lamp is lit, jump twice". There is never anything to open or close.

### 16.3 What a child sees

1. **A lamp tile** 💡 is a condition: **lit** (1) or **dark** (0). A child chooses what lights it: Mochi near, Onigiri sleepy, it is night, the finger is down.
2. **Its twin, the dark lamp** 🌑, is "otherwise": lit exactly when the first is dark.
3. **The dice tile** 🎲 is "sometimes"; **×2 and ×3** are as on the keypad.
4. **On the stage, only lit lines play:** a line whose number is 0 is shown faded, with its lamp dark, so the child sees why it did not happen.
5. **Each line is a strip of tiles;** a program is strips one under another. Nothing is ever put inside anything.

### 16.4 Worked examples (stand-ins)

| Lines | When | What happens |
|---|---|---|
| `⤴;` | always | jump once |
| `×2 ⤴;` | always | jump twice: 2 · jump = jump + jump |
| `💡near 🐾pounce;` `🌑near 💤;` | Mochi near (1) | pounce: 1 · pounce + 0 · nap |
| the same | Mochi far (0) | nap: 0 · pounce + 1 · nap |
| `🎲 ↻;` | dice 1 | flip |
| the same | dice 0 | nothing: 0 · flip is the empty line |
| `💡night ×3 💤;` | night (1) | nap three times |
| `0 💬;` | never | nothing, ever: a line switched off |

### 16.5 In the mathematics

1. **The lines form a monoid** under joining: joining is associative, and the empty line is its identity. Section 16.1's numbers act on it: 0 · *x* is the empty line, 1 · *x* = *x*, (*m* + *n*) · *x* = *m* · *x* + *n* · *x*, and *m* · (*n* · *x*) = (*m* · *n*) · *x*.
2. **Conditions are 0 or 1** (in the Wolfram Language, `Boole`), so a condition times a line is the line or nothing; "otherwise" is 1 − *c*; two conditions together, "near and night", are their product.
3. **Monoidal** (the owner's word, 01:13): the lines form a monoid that keeps order, and the numbers act on it as powers. For conditions, which are 0 or 1, *c* · (*x* + *y*) = *c* · *x* + *c* · *y*, which gives nested ifs for experts; for repeats it does not hold, since 2 · (*x* + *y*) is the whole group twice. See `docs/patterns.md`, P6.
4. **In the Wolfram Cloud,** the parser can rewrite each line *c* · *x* into the moves of *x* repeated *c* times, with *c* worked out at the moment it runs, which is the string and term rewriting of the free-form language.

### 16.6 A first trial (28 November 2026, 01:10)

A scratch trial, outside any repository, read the program `💡near pounce; 🌑near ×2 nap; 🎲 flip;` by multiplying each line by its numbers:

| Mochi near? | Dice | What happens |
|---|---|---|
| yes | 1 | pounce, flip |
| yes | 0 | pounce |
| no | 1 | nap, nap, flip |
| no | 0 | nap, nap |

No if and no bracket anywhere: only lines, and the numbers in front of them.

### 16.7 Still to settle

1. **What lights a lamp:** which conditions a child can choose, and how they are shown.
2. **When conditions are read:** once when ▶ is pressed, or again before each line.
3. **Whether numbers other than 0 to 3** may be written, and by whom (older children).
4. **The symbols** for lit lamp, dark lamp and dice, in the list of section 15.

## 17. Tiny nets of our own, for the free form

*The owner, 28 November 2026, 01:24: "can we find a way for our free-form language to train small, tiny neural networks that work on a short sentence and avoid using Anthropic? Not because I don't want to pay them money, because I want to teach those kids when they grow up how to make their own neural networks." And: "I would like to have both options."*

### 17.1 Both readers

1. **Our own tiny nets,** the first choice, above all for children: they run in the Wolfram Cloud, the children's words stay there, and they teach how nets are made.
2. **The AI-model,** the second option, through a kernel with its key, for phrases our nets cannot yet read.
3. **Either way, one checker:** the reader only proposes a Pyon line; the exact grammar checks it; the child accepts it as tiles (captured patterns, P16).

### 17.2 What is already shown ("CCN nets" and "monoid nets")

1. **CCN nets** (GitHub ccn-nets) and **monoid nets** (GitHub monoid-algebra-nets) are the owner's names for the two repositories of our small nets.
2. **SubjectNet** (ccn-nets, `free-form/subjectnet/`), beside the free-form motion reader: one hidden layer, 65,634 numbers, trained in about one second, in our own NumPy code and in Wolfram; 99.5 to 100 % on template parts with unseen words, and 88 % (21 of 24) on harder sentences.
3. **TensorNets** (monoid-algebra-nets): small Transformers on ⨁/⨂ expressions, 84.5 % exact match from infix to prefix; 95.5 % of integrations verified by differentiation; and four lessons, from an LSTM seq2seq to building one's own Transformer.

### 17.3 The plan

1. **The grammar writes its own training data:** from each Pyon line, the Cloud makes thousands of loose phrases, with synonyms ("hop", "jump", "ぴょん"), filler words ("please", "and then", "um"), other orders, and misspellings ("jmup"), as SubjectNet's templates and TensorNets' symbolic data were made.
2. **The net's job is kept tiny:** it labels each word as a move, a number, a who, a condition, or filler; the exact grammar then assembles the line. A labeller that reads pieces of words, not whole words, copes with bad spelling.
3. **Small enough to train in seconds,** in the Wolfram Cloud, with the same net in Python, as SubjectNet is.
4. **Good enough at 90 %:** a wrong label shows as a wrong tile, and the child taps the right one; the correction becomes a new training example.

### 17.4 Teaching children how nets are made

1. **"Teach Mochi a new word":** a child says "boing", then shows Mochi that it means jump; that is a new example, the net retrains in a second, and Mochi now understands "boing".
2. **Watch it learn:** a child's version of SubjectNet's "fly over" page, where the word lights its way through the net to its label.
3. **When they are older:** the lessons of monoid nets, up to building their own Transformer.
4. **The aim is the ideology** (`docs/ideology.md`): to teach children, when they grow up, to make their own neural nets.

### 17.5 Still to settle

1. The labels and the size of the first net.
2. How a child's new words are kept: in that child's account only, under the regulatory document.
3. When the AI-model is used, and how a parent or teacher switches it off.

## 18. The first keypad trial (28 November 2026)

*The owner, 01:44: "prepare a keypad as such and we start programming some simple phrases in Pyon and see how it goes"; 01:53: "the purpose is to explore the language on the keyboard and its display".*

### 18.1 What is built

1. **One page,** `index.html`, built from `src/pyon.html` by `tools/build.py`: the stage with Mochi and Onigiri, the story strip of six tiles behind a green ⚑, and the twelve keys of the mockup, drawn from `docs/mockups/keypad-twelve-keys.svg` itself.
2. **The display answers every key:** a tap makes Mochi do the move at once and puts its tile in the strip. A held key says its name aloud; ▶ plays the strip, with a glow on the tile being done, and Onigiri cheers "わーい!" at the end; ↺ takes back the last tile; a tile tapped does its move once.
3. **×2 and ×3 multiply the whole line** (patterns P3, P5): their tiles stand in front of the moves, and Mochi counts aloud, いち、に、さん. At most nine times a line, and six tiles a strip.
4. **The stop key** halts everything at once and adds no tile.
5. **The grown-ups' corner,** opened by holding ⚙: English or Japanese, sounds, four or three keys a row (to compare the two sizes of section 14.5 on a real phone), the strip as Pyon text and as the code points that would be sent, and a box for typing phrases.
6. **Phrases,** one a line ending with a semicolon, in stand-ins, code points or words: `⤴;`, `×2 ⤴ 💬;`, `🎲 ↻;`, `0 💤;`, `jump jump nya;`. A number anywhere in a line multiplies the whole line: none, or 1 (also written 1x), is once; 2, ×2 or 2x twice (owner, 02:10: "Default is nothing or 1x"); 0 makes it vanish; 🎲 is drawn as 1 or 0 when the line runs; unknown words are named kindly and left out.

### 18.2 What this trial is not

1. **The phrases are read by PyonKernel,** Pyon's grammar in the Wolfram Cloud (section 18.3), once the owner has deployed it; the page's own reader, with the same rules, is used only when "this page" is chosen in the grown-ups' corner, and the page never falls back to it silently.
2. **Nothing is kept:** no account, no saving, no storage on the device.
3. **Not yet:** the lamps 💡 and 🌑, the tap trigger, Onigiri as the one who acts, more than one line in the strip, and the drag to the bin.

### 18.3 PyonKernel, the grammar in the Wolfram Cloud

1. **Where:** `kernel/ff_pyonkernel.nb`, one cell, saved by the front end itself, which deploys `https://www.wolframcloud.com/obj/ccn2/PyonKernel` when the owner evaluates it, as the build rules require; one grammar of the free-form language in one Cloud object (pattern P11).
2. **What it does:** `mode=read` with `text` (or `text_b64`) returns JSON: each line with its numbers, its dice as drawn, how many times it happens, its moves, its unknown words and its Pyon text; the steps, each line *c* · *x* rewritten into the moves of *x* repeated *c* times (section 16.5.4); and kind notes. `mode=ping` says which deployment is live.
3. **Public, and safe so:** no key, nothing stored, only the text sent is read; browsers may call it only from `https://lossofgenerality.github.io`; at most 2,000 characters, 12 lines, 9 times a line, 12 moves a line and 80 steps.
4. **Tested** on a Wolfram kernel with every Cloud write blocked, before release: ping; `×2 ⤴ 💬; 0 💤;`; loose words with "dance" unknown; 2 · 3 and 2 · 3 · 3 capped at 9; Pyon's own code points; ぴょん, にゃ and 2回.
5. **Live** (deployed by the owner, 28 November 2026, 02:41): `ping` answers `PyonKernel 2026-11-28 02:17`; the test phrases read as above; a call from `https://lossofgenerality.github.io` is answered, with `access-control-allow-origin: *`, and one from any other origin is refused.
6. **The strip through the Cloud** (owner, 02:46, "2.1 agreed"): ▶ sends the strip to PyonKernel as Pyon's code points, such as U+E101 U+E131 U+E110 U+E120 `;`, and Mochi plays the line that comes back, with a glow on each tile. Each key still answers at once on the stage, in the page. While the Cloud is asked, Mochi shows "☁ …"; if it does not answer, Mochi shows "☁ ?", nothing is played, and the grown-ups' corner says why. The page reads the strip itself only when "this page" is chosen there.

## 19. The square: a geometrical space for the creatures (28 November 2026)

*The owner, 04:07: "give these guys a geometrical space so their code move them around a square screen"; 04:09: "add a keyboard swap when u are out of space, look at your older keypads e.g. math vs. persons".*

### 19.1 Two keypads, swapped by two tabs

1. **As in the CCN Keypad's tabs:** two picture tabs above the keys, Mochi for the tricks and a little grid for the square; each keypad keeps twelve keys, all visible, four a row.
2. **The tricks keypad** is the twelve keys of section 14.3, unchanged.
3. **The square keypad:** a blue row of arrows (↑ ↓ ← →, U+E114 to U+E117); a mint row for who acts (Mochi, Onigiri, both, U+E140 to U+E142) and a new line (the semicolon); and the orange row (wait, ×2, ×3, stop). Original drawings, in `art/space-keys.svg`.

### 19.2 The square

1. **A grid of 6 × 6 squares** for the youngest (8 × 8 in the grown-ups' corner), (0, 0) at the bottom left; Mochi starts at (1, 1) and Onigiri at (4, 1).
2. **An arrow moves a creature one square** and leaves a paw print, pink for Mochi and green for Onigiri; at a wall it squishes, "ぷに!", and stays where it is.
3. **The tricks still work on the square,** done where the creature stands.
4. **▶ starts every story from the same squares,** with the paw prints cleared, so that what is drawn is the program's drawing.
5. **The board follows the strip** (owner, 04:44: "clear all the symbols and the dots remain on the board"): after each ↺, the creatures go home and the strip's arrows are walked again at once, as the keys did, with their paw prints; an empty strip leaves an empty board.

### 19.3 A story of strips, and who acts

1. **Up to four lines,** one strip each, one under another; the new-line key starts the next; the current line is outlined, and a tap on a line makes it current; ↺ takes back the last thing done, a line included.
2. **Who acts** stands at the head of a line; a line without one keeps the one before, Mochi at first; "both" moves the two together.
3. **The square in four lines:** `×3 →; ×3 ↑; ×3 ←; ×3 ↓;`; a staircase in one: `×4 → ↑;` (at most nine times a line).
4. **Still no brackets and no if:** one line, one strip; the numbers in front act on the whole line (patterns, P5, P17).

### 19.4 In the Wolfram Cloud

1. **PyonKernel learns the arrows and who acts:** `read` takes `grid`, `mochi_at` and `onigiri_at` as well, and each step returns who acts, where both creatures stand after it, and any bump; the page only draws (patterns, P10).
2. **Where a creature ends is the sum of its steps,** which does not depend on their order; the path it draws does: both kinds of monoid at once (patterns, P6).
3. **Tested** on a Wolfram kernel with every Cloud write blocked: the square returns Mochi to (1, 1); Onigiri bumps at the right wall; "both" moves the two; a line without who acts keeps the one before; Pyon's code points read as words do. The notebook was saved by the front end itself (one Input cell; nine comment openers, nine closers; SyntaxQ true). Deployed by the owner at 04:33 and checked live: `PyonKernel 2026-11-28 04:17`; the square sent as code points brings Mochi back to (1, 1); Onigiri bumps at (5, 1); "both" jumps together.

## 20. The lamps: a third keypad of canned booleans (28 November 2026)

*The owner, 04:49: "Make a third keypad where the booleans reside"; "not sure but we can do canned booleans?"*

### 20.1 The lamps keypad

1. **A third tab,** a lit lamp, beside the tricks and the square; twelve keys, all visible.
2. **Yellow row, lit lamps:** 💡near (U+E150), 💡wall (U+E151), 💡home (U+E152), and the dice 🎲 (U+E153).
3. **Night-blue row, dark lamps:** 🌑near (U+E158), 🌑wall (U+E159), 🌑home (U+E15A), and ×0 (a line switched off).
4. **The orange row,** as on the other keypads.

### 20.2 What a lamp reads (canned booleans)

1. **near:** Mochi and Onigiri side by side, or on one square.
2. **wall:** the one acting stands against a wall of the square.
3. **home:** the one acting is on its home square.
4. **the dice:** 1 half the time.
5. **A dark lamp is 1 − *c*** (patterns, P2); each lamp is a number, 1 or 0, in front of its line, multiplied with the line's other numbers (P1, P3). There is no if: a line multiplied by 0 simply vanishes.

### 20.3 When, and what the child sees

1. **Read when the line's turn comes,** where the creatures stand at that moment (section 16.7.2, decided so).
2. **A tap on a lamp key** shows what the lamp reads now: "💡 = 1" or "🌑 = 0", with a little tune or a yawn.
3. **During ▶,** each line's lamps glow and show their numbers before the line plays; a line that came to 0 is faded and does nothing.
4. **For example:** `Mochi ×3 →; 💡near nya; 🌑near nap;`: Mochi walks onto Onigiri's square, "💡 = 1", にゃ; then "🌑 = 0", and the nap line vanishes.

### 20.5 The legend (owner, 05:07: "we need a legend for all keys to know what they do"; "Make it a part of the documentation")

1. **In the page,** a ? at the top left of the stage opens the legend: every key of the three keypads, with its picture, its names in English and Japanese, its stand-in and code point, and what it does; then the strip and the controls.
2. **In the documentation,** `docs/legend.md` and `.pdf`, generated by `tools/legend.py` from the same table of keys in the page, with each key's picture cut from the page itself (`docs/legend/`); so the two never disagree.

### 20.4 In the Wolfram Cloud

1. **PyonKernel reads the lamps** and returns, for each line, every lamp with its name, lit or dark, and its value, and the line's times with the lamps multiplied in.
2. **Tested** on a Wolfram kernel with every Cloud write blocked: home lit at the start; near lit after Mochi walks onto Onigiri's square, and dark lamps the complement; wall lit for Mochi after a bump, not for Onigiri in the middle; 0 and the dice. The notebook was saved by the front end itself (one Input cell; eleven comment openers, eleven closers; SyntaxQ true). Live once the owner evaluates it.

## 21. Program spaces: where children keep their programs (28 November 2026)

*The owner, 05:44: "Create program spaces so the kids could save their programs. We can do it in Wolfram cloud"; 05:51: the code is the child's own (intellectual property), and "noting in code is personal data".*

### 21.1 What a space is

1. **A shared box of nine slots** in the Wolfram Cloud: one private object, `ccn2/Pyon/spaces/<code>`, with a random code of eight letters and digits.
2. **Made by the owner** with `pyonMakeSpace[]`, defined in `kernel/ff_pyonkernel.nb`, which returns the new code; the page can never make or remove a space, only fill the slots of one that exists. Removing a space is the owner's, by `DeleteFile`.
3. **A slot holds** the program's Pyon text (its code points) and when it was saved; nothing about who saved it.

### 21.2 What the child and the grown-up do

1. **The grown-up opens a space** in the grown-ups' corner by its code, or by a link ending in `#code`, such as `…/ccn-pyon/#abcd2345`; the code is held only while the page is open, and nothing is kept on the device.
2. **The fourth tab,** a little box, shows the nine slots; a filled slot shows its program's first move as its picture.
3. **Put away:** tap the box key, then a slot: the strip is kept there. **Clear:** tap the eraser, then a slot. **Load:** tap a slot: its program comes back into the strip, line by line, ready to play.

### 21.3 In the Wolfram Cloud

1. **PyonKernel's new modes,** `list`, `save`, `load` and `clear`, take the space's code and a slot (1 to 9); a program is 1 to 2,000 characters, kept as data and never run.
2. **Tested** on a Wolfram kernel with the Cloud replaced by an in-memory stand-in: a space made, two slots saved, listed, loaded and one cleared; a slot outside 1 to 9, an unknown space and an empty program refused. In a phone-sized browser with a stand-in kernel: a program of two lines put away, the strip emptied, and the program loaded back exactly. The notebook was saved by the front end itself (one Input cell; twelve comment openers, twelve closers; SyntaxQ true).

### 21.4 Ownership

1. **A saved program is its maker's own work** (regulatory document, section 2.1, corrected that morning); a blockchain option is to come for settling who made what.

## 22. Every program is a Cloud object (28 November 2026; more details to come from the owner)

*The owner, 06:00: "when the child saves the program it has a unique name group/user/program_id, group might be <5 or >12 indicating the age of the child"; for example `>12/noor/spiral_1`; 05:59: "that is how my current Unity games are maintained in the Wolfram cloud"; 06:05: "each program forms a cloud object which provides its address, data, synchronization, space for its code and more".*

### 22.1 What the Cloud object gives a program

1. **Its address:** a unique path, `<group>/<user>/<program_id>`, under `ccn2/Pyon/programs/`; the same path opens it in the page, in the external viewer and from Wolfram.
2. **Its data:** the program's Pyon text (its code points) and when it was saved.
3. **Synchronisation:** one object, read and written by every page and device that opens the path, so that all see the same program.
4. **Space for its code:** room beside the Pyon text for what grows with it, such as Wolfram phrases for older children (ideology, section 4).
5. **And more,** to be added by the owner.

### 22.2 The path

1. **Group:** the age group of the child, such as `<5` or `>12`.
2. **User:** the child's name in Pyon.
3. **Program:** its name, such as `spiral_1`.
4. **Proposed, for the owner to settle:** groups stored as `lt5`, `5to8`, `8to12` and `gt12` (since `<` and `>` are awkward in Cloud names and links), shown as `<5` … `>12`; user names as nicknames chosen by a grown-up; for children who cannot yet type, an automatic program name from the first move and a number (`right_1`), which a grown-up can rename.

### 22.3 The external program viewer

1. **A stand-alone single page:** a large tiled 2D square, the big brother of the phone's little square, with an input box on top that takes a path such as `>12/noor/spiral_1`, and plays that program with the same creatures, paw prints and lamps.
2. **It replaces the nine slots of section 21** as the way programs are kept, once the details are settled; the slot-based kernel of 05:57 is not to be deployed.

## 23. Again: the while loop as one more factor of a line (2 December 2026)

*Proposed by Hikari at 02:03; the owner's answers at 02:38: "yes to all". Built and tested the same night.*

1. **The key:** **again** 🔁 (U+E154, もういちど), on the lamps tab in place of wait. It goes with a line's lamps; one a line.
2. **What it does:** the line's lamps and dice are read before every round; the line is done again while they all read 1. *again 🌑wall →* walks to a wall; *Onigiri again 🌑near ←* walks Onigiri until it is beside Mochi.
3. **A factor, as numbers are (3.1, yes):** a number in an again line caps its rounds: *again ×3 💡home ⤴* jumps at most three times, and only while at home.
4. **When the lamps are read (3.2, yes):** after each whole round of the line, never in the middle of one, so a child can predict it, and the kernel and the page agree step by step.
5. **The ceiling (3.3, yes):** at most 9 rounds, as a line is done at most nine times. When the ceiling is reached with the lamps still lit (*again 💡home 💬*), the one acting is dizzy (💫 9!) and the notes say so; 🛑 still stops everything at once.
6. **In the monoid:** a number *n* gives *xⁿ* and a lamp *b* gives *b · x*; again gives one term of 1 + *x* + *x*² + …, the first power after which the lamps read 0: the guarded Kleene star. No if, no brackets: still one line, read left to right (patterns, P17).
7. **Where it lives:** the page's reader (`readInPage`), PyonKernel (`ff_pyonkernel.nb`, `againWords`, `doRound`), the key picture `k-again` in `art/space-keys.svg`; each line's answer carries `again` and `ceiling`.

© Computational Classnotes · CC BY-NC-SA 4.0
