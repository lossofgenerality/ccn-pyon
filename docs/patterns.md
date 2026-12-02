# Pyon · Captured patterns

*A running list of patterns found while designing Pyon, each crystallised into a small rule, so that they can serve the free-form language and CCN's other little languages. Begun 28 November 2026 at the owner's request: "we need to capture these experiences, see if we can crystallize them into a language"; "for now, put it in Pyon".*

*By Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory*

Each entry gives the pattern, its rule, where it came from, and where it is used. New entries are added at the end, numbered P1, P2, and so on.

© Computational Classnotes · CC BY-NC-SA 4.0

## P1. The vanishing zero

1. **Pattern:** a condition becomes a number, 1 when true and 0 when false, placed in front of a line.
2. **Rule:** 1 · *x* = *x*; 0 · *x* = the empty line, which does nothing. No if is needed.
3. **From:** the owner, 28 November 2026, 01:05: "if you have a string, you multiply by zero, you get zero".
4. **Used in:** design, section 16; the lit lamp 💡.

## P2. Otherwise is one minus the condition

1. **Pattern:** the "else" of a condition *c* is its complement.
2. **Rule:** *c* · *x* + (1 − *c*) · *y*: exactly one of *x* and *y* survives when *c* is 0 or 1.
3. **Used in:** design, section 16.1; the dark lamp 🌑.

## P3. Repeating is multiplying

1. **Pattern:** doing a line *n* times is *n* times the line.
2. **Rule:** 2 · *x* = *x* + *x*; *m* · (*n* · *x*) = (*m* · *n*) · *x*. The ×2 and ×3 keys are this multiplication, not a separate "repeat" construction.
3. **Used in:** design, section 16.1 and the keypad.

## P4. Chance is a number

1. **Pattern:** "sometimes" is a 0 or 1 drawn at random.
2. **Rule:** 🎲 · *x* is *x* half the time and nothing the other half; "rarely" is 1 one time in five.
3. **Used in:** design, section 16.1; the dice 🎲.

## P5. Flat lines, no brackets

1. **Pattern:** one line is one story strip, read left to right, with its numbers in front; a number in front applies to the whole line and only to it. What other languages put in brackets goes on a line of its own.
2. **Rule:** a program is a sum of lines, *c₁* · *x₁* + *c₂* · *x₂* + …; numbers in front multiply one another left to right; nothing is ever opened or closed.
3. **From:** the owner, 01:07: brackets are "ghastly, deadly" for new programmers; mathematicians drop them all the time, by abuse of notation (01:09).
4. **Used in:** design, section 16.2; every level for children.

## P6. Nesting by distributivity

1. **Pattern:** for experts, brackets come back, and a nested if is a nested product.
2. **Rule:** for a condition *c*, which is 0 or 1, *c* · (*x* + *y*) = *c* · *x* + *c* · *y*; so *c* · (*d* · *x* + (1 − *d*) · *y*) is "if *c*, then (if *d*, *x*, else *y*)".
   2.1. **Monoidal, in the owner's word** (01:13): joining lines ("+", meaning "then") is the monoid operation, associative, with the empty line as identity, and it keeps order: *x* + *y* is not *y* + *x*. The numbers in front act on this monoid as powers: *n* · *x* is *x* joined to itself *n* times, 0 · *x* the empty line; (*m* + *n*) · *x* = *m* · *x* + *n* · *x* and *m* · (*n* · *x*) = (*m* · *n*) · *x*.
   2.2. **Not a semiring** (a correction of 01:11): that would need the joining to commute, and it does not.
   2.3. **Distributing holds for conditions, not for repeats:** 2 · (*x* + *y*) is *x*, *y*, *x*, *y*, the whole group twice, not *x*, *x*, *y*, *y*, which is also what a child would expect. The Cloud's rewriting distributes only numbers that are 0 or 1.
3. **From:** the owner, 01:10: "if you give it parentheses, then you can have nested if statements by actually nesting these monoid expressions", the monoid algebra he spoke of before (tensors to monoids; the distributive law of DistributeNet, (*a* ⊕ *b*) ⊗ *c* → (*a* ⊗ *c*) ⊕ (*b* ⊗ *c*)).
4. **Used in:** the grown-up form of the free-form language; never shown to young children.

## P7. A code point under every picture

1. **Pattern:** each symbol is a Unicode code point; the editor draws it as a picture of our own, of any size; only the code point travels.
2. **Rule:** symbols from Unicode's Private Use Area (U+E000 to U+F8FF, and planes 15 and 16 for large sets), never unassigned code points, which Unicode may assign later; each little language takes a block of its own (Pyon: U+E100 to U+E1FF); each symbol has a stand-in for reading and testing.
3. **From:** the owner, 01:00 to 01:05.
4. **Used in:** design, section 15.

## P8. An opaque object and the door to its inside

1. **Pattern:** an object lives in the Wolfram Cloud in a form no one can read; one unary operator turns it into the plain form Python or C# would hold.
2. **Rule:** that operator, such as ⭔, can be switched off per account in the Cloud; the refusal holds for every other road to the same bytes.
3. **From:** the owner, 00:46, on ⭔ and the keys of the free-form language.
4. **Used in:** the free-form language; the regulatory document, section 4 (off for children).

## P9. Policy lives in the Cloud

1. **Pattern:** the language stays whole for everyone; what each account may do is decided in the Cloud, without changing the language or the page.
2. **Rule:** every operator and grammar can be switched on or off per account by the administrator.
3. **From:** the owner, 00:47: "you can use that similar concept for much of other little scripting languages".
4. **Used in:** the regulatory document, section 4.

## P10. The page sends text; the Cloud computes; JSON comes back

1. **Pattern:** the page's only scripts are for the keys and the display; it sends the program as text with a fetch, and shows the JSON that returns.
2. **Rule:** nothing is kept on the device; no computation is in the page, so none can be copied from it.
3. **From:** the owner, 00:44 and 00:53.
4. **Used in:** the regulatory document, section 1; design, section 15.3.

## P11. One grammar per Cloud object

1. **Pattern:** the free-form language is many grammars, a hundred or more, each in its own Wolfram Cloud object with its own memory; a line, up to its semicolon, is recognised, parsed and rewritten into Wolfram calls.
2. **Rule:** a new little language, such as Pyon, is one more grammar object, not a new system.
3. **From:** the owner, 01:00.
4. **Used in:** design, section 15.1.

## P12. The display answers every key

1. **Pattern:** every key pressed shows its effect on the display at once.
2. **Rule:** in Pyon, the creature acts on the stage the moment the key is tapped, and its tile appears in the story strip; as in the Fugue Composer's subject editor, the keys, the display and the text stay in step.
3. **From:** the owner, 00:15.
4. **Used in:** design, section 14.4.

## P13. One operator for loop and if

1. **Pattern:** an integer times a line, or times a group of lines in brackets for experts, repeats it that many times: that is the loop (a "for" or "do"). Times 1 keeps it once; times 0 throws it out: that is the if.
2. **Rule:** *n* ✕ *x* = *x* repeated *n* times; a condition is an *n* that is 0 or 1. One operator does the work of loops and ifs.
3. **From:** the owner, 28 November 2026, 01:15 to 01:17: "a time circle … a circle with an X inside it … it repeats it that many times. That's a loop. If it is zero, then that's an if statement."
4. **Its glyph is still to choose.** The circled times ⊗ already means the tensor product in TensorNets and DistributeNet, and the owner finds it "intimidating" for children (01:18); something "much more pleasant to look at" is to be chosen together. On the keypad it is already ×2 and ×3.

## P14. One human symbol hides a lot of machinery

1. **Pattern:** a symbol everyone understands stands for a large piece of work done in the Cloud: 🔐 makes an Ethereum-style key pair; a branch of a tree, on a key, could grow a whole tree by a Lindenmayer system (L-system).
2. **Rule:** where other languages need many imports and library calls, one symbol is enough; nobody needs to know how the lock works to know what a lock is for.
3. **From:** the owner, 01:14 to 01:15.

## P15. Loose phrases

1. **Pattern:** children, and anyone who spells badly, say what they want in a few loose words, as people speak at home; the free form accepts them, and leaves out the words a program does not need ("this", "that", "please", "and then").
2. **Rule:** a loose phrase is read into a Pyon line; the line, not the phrase, is what runs.
3. **From:** the owner, 01:19: "we want them to be loose … spoken loosely".
4. **Languages:** English first, others later.

## P16. Two readers, one checker

1. **Pattern:** a loose phrase is read by one of two readers: the AI-model, which needs a key, or **our own small neural nets**, which also teach the public how neural nets are made (owner, 01:20: "we're going to use both").
2. **Rule:** whichever reads it, the reader only **proposes** a line; the exact grammar in the Wolfram Cloud checks it, and the child sees it as tiles and accepts or changes it. A wrong guess never runs unchecked. This is the design of TensorNets (GitHub monoid-algebra-nets): each net paired with an exact symbolic counterpart that labels its training data and checks its answers.
3. **Small nets already do this** (read on 28 November 2026 in GitHub ccn-nets and monoid-algebra-nets):
   3.1. **SubjectNet** (ccn-nets `free-form/subjectnet/`), the free-form language's own small net beside its motion reader, which turns spoken English such as "rise 4 while spinning counterclockwise then move right 3" into motions: one hidden layer, 65,634 numbers, **trained in about one second**, our own NumPy code and two Wolfram versions. It is right on 99.5 to 100 % of template parts with unseen words, and on **21 of 24 (88 %) of harder sentences**, which its guide calls the honest measure.
   3.2. **TensorNets' small demos** (monoid-algebra-nets): a Transformer with 2 layers and width 64 turns ⨁/⨂ expressions from infix to prefix with **84.5 % exact match**; a 2-layer Transformer learns integration with **95.5 % (beam 5) of answers verified by differentiation**.
   3.3. **So:** small nets are fast and often right on tiny expressions, but not always, which is exactly why the exact checker of this pattern is needed. Pyon's phrases are shorter still.
4. **Privacy:** with the AI-model, a child's words go to an outside service; with our own nets they stay in the Wolfram Cloud (regulatory document, section 3).

## P17. A monoid makes the grammar small

1. **Pattern:** when the expressions of a little language form a monoid, with numbers acting on them (P3, P6), its grammar shrinks to almost nothing: no nesting, no precedence, no brackets, and nothing to open or close.
2. **Rule:** such a language needs only three things:
   2.1. **an alphabet:** a table of symbols, each with its code point, stand-in and loose words (P7, P15);
   2.2. **a line:** a word over that alphabet, read left to right, ending with its semicolon;
   2.3. **an action:** the numbers in a line multiply one another and act on the whole line, *c* · *x* rewritten as *x* repeated *c* times, 0 as the empty line.
   Reading a line is then one loop over its characters (a number, a symbol or a word), and no parse tree is built.
3. **From:** the owner, 28 November 2026, 03:59: "so much smaller grammars, given the assumptions we spoke and the monoid structure of expressions can reduce the design and labour."
4. **Shown in:** PyonKernel (`kernel/ff_pyonkernel.nb`, design section 18.3), deployed that night: its whole grammar is one table of twelve keys and one reading loop, written, tested and deployed in under an hour; its only faults in testing were in the alphabet ("2回") and in a pattern's characters (`*)`), never in the structure.
5. **For the free-form language:** many of its grammars could be one engine with one alphabet table each, in its own Cloud object (P11), with the operators each account may use switched in the Cloud (P9); the upgrade planned before the end of 2026 could start from this.


## P18. Every program is a Cloud object

1. **Pattern:** each program a child or anyone writes is its own object in the Wolfram Cloud, named by a path.
2. **Rule:** the object gives the program its address (the path), its data (the text and when it was saved), synchronisation (one object for every page and device that opens it), and space for its code and whatever grows with it; the same path opens it everywhere.
3. **From:** the owner, 28 November 2026, 06:05: "each program forms a cloud object which provides its address, data, synchronization, space for its code and more"; it is how his Unity games are kept in the Wolfram Cloud (05:59).
4. **Used in:** design, section 22; for the free-form language's other grammars too (P11).

## P19. The while loop is one more factor

1. **The pattern:** a loop with a condition is not a new statement but one more factor in front of a line: *again*, which re-reads the line's lamps after each round and stops when they read 0, capped by the line's number or a fixed ceiling.
2. **Why:** the grammar keeps its single rule (a line, read left to right, every factor multiplies it); the child learns nothing new about where things go, only one more key.
3. **In algebra:** the guarded Kleene star, 1 + *x* + *x*² + …, of which the lamps choose one term; with the ceiling, a finite sum, so every program ends.
4. **From:** the owner, 2 December 2026 ("discuss while boolean as another monoid operation", 29 November; "yes to all", 02:38). Design, section 23.

© Computational Classnotes · CC BY-NC-SA 4.0
