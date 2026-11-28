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

© Computational Classnotes · CC BY-NC-SA 4.0
