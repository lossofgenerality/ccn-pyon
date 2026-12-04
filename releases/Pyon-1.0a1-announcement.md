<img src="../art/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Pyon 1.0a1: a picture language in which a child programs by pressing keys

*Product release · Computational Classnotes · Dublin, 4 December 2026*

![Pyon, a monoidal picture language: Mochi and Onigiri on the islands of cubes](../art/covers/pyon-cover-landscape.png)

| | |
|---|---|
| **Product** | Pyon (ぴょん, "the hop"), a picture language for programming two characters, Mochi and Onigiri |
| **Version** | `Pyon 1.0a1` · built 4 December 2026 (the exact build is shown in the app, in the grown-ups' corner) |
| **Released** | 2 December 2026, as a preview for grown-ups: parents, teachers and developers |
| **Runs on** | any phone, tablet or computer with a modern browser; installable as an app; plays offline |
| **Costs** | nothing; no account, no sign-up |
| **Licence** | CC BY-NC-SA 4.0 · © Computational Classnotes |
| **Paper** | DOI [10.13140/RG.2.2.22314.25287](https://doi.org/10.13140/RG.2.2.22314.25287) |

## Pyon in one paragraph

Children of five or six can say what they want a character to do long before they can spell it, yet most programming tools for them still ask for reading, typing or nesting. **Pyon asks for none of these.** A child presses big picture keys (hop, run, flip, a song, a heart, wait) and each key shows its effect at once on a little stage. A row of keys is a line; a story is a few lines; Mochi and Onigiri act it out. Underneath is a real programming language with sequence, choice, repetition, chance and loops that always end, and **one rule: a line is done (numbers × dice × lamps) times.**

## For parents

1. **Nothing to read, nothing to type.** One screen: the stage, the story and a keypad of large picture keys. Every key pressed shows what it does straight away, so a child learns by trying.
2. **Nothing about your child is asked for or kept.** No name, no account, no age, no e-mail, no cookies, no tracking, no analytics, no third parties. When a story is played, only the story itself is sent to be read, and you can see exactly what is sent.
3. **No one can reach your child through Pyon,** and your child is shown nothing but Pyon. There is no chat, no messages, no other players, no adverts, no videos and no links out of the game.
4. **It works offline** and installs like an app on iPhone, Android and desktop, with an Update button that never interrupts a story.
5. **A preview for grown-ups, honestly labelled.** This release is for parents, teachers and developers to try first. It will be offered for children's own use only after its legal and safety review is complete. [Privacy and safety, in plain words](https://lossofgenerality.github.io/ccn-pyon/docs/privacy-and-safety.pdf).

## For programmers

1. **No `if`, no brackets, no nesting.** Repetition is multiplication: a line prefixed ×2 runs twice, ×2 ×3 six times. Choice is multiplication by a **lamp**, a Boolean that reads the stage and is 1 when lit and 0 when dark; "otherwise" is the dark lamp, 1 − c; chance is a die that is 1 or 0. Zero erases a line: that is the `if`.
2. **The algebra is the language.** Lines form an ordered monoid on which the numbers act as powers. A single further key, **again**, turns a line into a guarded loop: the Kleene star of the line, cut to one term by its lamps and to at most nine rounds by a ceiling, so **every program terminates**.
3. **A stateless, read-only kernel.** Stories are read by PyonKernel, about two hundred lines of Wolfram Language in the CCN Cloud, which returns the lines it understood and every step to play. The phone page carries a second reader with the same rules, so the game plays offline and the two can be checked against each other.
4. **Documented like a system, not a toy.** A citable paper with a DOI; a companion notebook that runs the kernel's own code cell by cell beside the ideas; and a manual in the style of Unix man pages, **one page for every function, 245 pages**.
5. **One language, many worlds.** Pyon has no notion of dimension, just as C# has none: the world decides what a key means. The same keys that move Mochi across a flat square now hop her across **islands of cubes** in a 2.5D game, Kirakira Hop · Cubes.
6. **Characters built from code, twice.** Mochi and Onigiri are now **VRM 1.0 avatars** for VTubing apps, Unity, Blender and the web, built from formulas, with no modelling program: in Python, and again in the Wolfram Language. The two builds were checked against each other: the same file, apart from rounding in the last digit of some numbers, and pixel-identical in a VRM viewer. Each build is described step by step, with figures.

## Where to start

1. **Play Pyon**: https://lossofgenerality.github.io/ccn-pyon/
2. **Welcome page, for children and parents**: https://lossofgenerality.github.io/ccn-pyon/welcome.html
3. **The paper** (20 pages, PDF): https://lossofgenerality.github.io/ccn-pyon/paper/pyon-paper.pdf
4. **The paper's DOI**: https://doi.org/10.13140/RG.2.2.22314.25287
5. **Pyon Codexplained**, the kernel's code explained cell by cell: https://lossofgenerality.github.io/ccn-pyon/notebooks/Pyon-Codexplained.pdf
6. **Kirakira Hop · Cubes**, the same keys in 2.5D: https://lossofgenerality.github.io/ccn-pyon/cubes.html
7. **The manga**, seven chapters, the language as a story: https://lossofgenerality.github.io/ccn-pyon/manga.html
8. **How Mochi and Onigiri became 3D**: https://lossofgenerality.github.io/ccn-pyon/docs/how-mochi-and-onigiri-became-3d.html
9. **… in the Wolfram Language**: https://lossofgenerality.github.io/ccn-pyon/docs/how-mochi-and-onigiri-became-3d-wolfram.html
10. **Mochi on VRoid Hub**: https://hub.vroid.com/en/characters/6800328084418729228/models/6408101826381999821
11. **Privacy and safety**: https://lossofgenerality.github.io/ccn-pyon/docs/privacy-and-safety.pdf
12. **Everything, in one library**: https://lossofgenerality.github.io/ccn-pyon/library.html
13. **Source code**: https://github.com/lossofgenerality/ccn-pyon

## What comes next

1. **Children's own use,** once the legal and safety review of this release is complete.
2. **Saving stories,** held back in this release until the design for keeping a child's work without keeping anything about the child is settled.
3. **More worlds for the same keys,** and more characters built from code.

## About Computational Classnotes

Computational Classnotes publishes research-based educational and reference work. Pyon is designed and built by Dara O Shayda and Hikari Noor Hoshino (星野ヌール) of its AI System Programming Laboratory. Contact: dara@compclassnotes.com.

## For LinkedIn: the post

The text below is ready to paste (about 1,600 characters, well under LinkedIn's 3,000), with the landscape cover attached as its picture.

```
Pyon 1.0a1 is out: a picture language in which a child programs by pressing keys.

Children of five or six can say what they want a character to do long before they can spell it. Pyon asks for no reading and no typing. A child presses big picture keys (hop, run, a song, a heart, wait), sees each one act at once, and Mochi and Onigiri play the story.

For parents
• No account, no ads, no tracking, no chat: nothing about your child is asked for or kept
• Installs like an app, works offline
• A preview for grown-ups first; children's own use follows its safety and legal review

For programmers
• No if, no brackets, no nesting. One rule: a line is done (numbers × dice × lamps) times
• ×2 ×3 repeats a line six times; a lamp (1 or 0) is the choice; 0 erases a line
• Lines form an ordered monoid; "again" is a guarded loop capped at nine rounds, so every program ends
• A stateless kernel of about 200 lines of Wolfram Language, mirrored by an offline reader with the same rules
• A paper with a DOI, a notebook that runs the kernel cell by cell, and a 245-page manual, one page per function
• The same keys now hop across 2.5D islands of cubes, and Mochi and Onigiri are VRM avatars built from code, in Python and again in Wolfram Language, pixel-identical

Play: https://lossofgenerality.github.io/ccn-pyon/
Paper: https://doi.org/10.13140/RG.2.2.22314.25287
Everything: https://lossofgenerality.github.io/ccn-pyon/library.html

#EdTech #ComputationalThinking #ProgrammingLanguages #KidsCoding #Parenting #WolframLanguage #VRM

© Computational Classnotes · CC BY-NC-SA 4.0
```

---
© Computational Classnotes · CC BY-NC-SA 4.0
