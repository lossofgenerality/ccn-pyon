# © Computational Classnotes · CC BY-NC-SA 4.0
# The cells of notebooks/Pyon-Codexplained.nb, written as a Wolfram Language list of {style, content}; the kernel's code is taken line for line
# from the deployed cell (its source, kept with the owner). The notebook was built and evaluated on the owner's Mac from this list.
# Builds the cell list of "Pyon Codexplained" as Wolfram Language text (a list of {style, content}).
import pathlib, textwrap
SRC = pathlib.Path("/home/claude/scratch/pyonkernel-ccn.txt").read_text().split("\n")
L = lambda a, b: "\n".join(SRC[a-1:b])          # lines a..b of the deployed cell, verbatim
ded = lambda s: textwrap.dedent(s)
def unindent(s, n): return "\n".join(l[n:] if l.startswith(" "*n) else l for l in s.split("\n"))

cells = []
T  = lambda s: cells.append(("Text", s))
S  = lambda s: cells.append(("Section", s))
SS = lambda s: cells.append(("Subsection", s))
I  = lambda s: cells.append(("Input", s.strip("\n")))
C  = lambda s: cells.append(("Code", s.strip("\n")))   # shown, never evaluated
IT = lambda s: cells.append(("ItemNumbered", s))

cells.append(("Title", "Pyon Codexplained"))
cells.append(("Subtitle", "A picture language for children in which a line is a product: its ideas and its kernel's code, cell by cell"))
cells.append(("Author", "Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory, Computational Classnotes · 2 December 2026"))
T("© Computational Classnotes · CC BY-NC-SA 4.0")
T("This notebook explains Pyon (ぴょん) from the inside. Each idea of the language is stated in a text cell and then shown working in the cells that follow. The code is PyonKernel's own: the definitions below are copied line for line from the cell deployed in the CCN Cloud on 2 December 2026 at 02:40 UTC (kernel/ff_pyonkernel.nb, PyonKernel 2026-12-02 02:40). Here they are run in your own kernel, so you can try every story and change every rule. The companion paper is paper/pyon-paper.pdf in GitHub ccn-pyon; the game is at https://lossofgenerality.github.io/ccn-pyon/.")
T("codexplain: code explain, as in explain something by its construction code.")
T("How to use it: evaluate the cells from top to bottom (Evaluation ▸ Evaluate Notebook). Nothing in this notebook deploys anything or writes to the CCN Cloud. One section, near the end, reads the live kernel over the web (read only) and compares its answers with this notebook's; it is the only cell that needs the network. Cells in the grey Code style are shown for reading only and are never evaluated.")

S("1. The idea: a line is a product")
T("A child writes a story by pressing picture keys. A story is a list of lines, each ending with a semicolon. A line is read left to right: who acts (Mochi, Onigiri or both), then numbers and lamps, then moves (jump, run, flip, nap, にゃ, sing, heart, surprise, wait, and the four arrows).")
T("Pyon has one rule: a line is done (numbers × dice × lamps) times. Repetition is multiplication by 2 or 3. Choice is multiplication by a lamp, which reads the stage and is 1 when lit and 0 when dark. \"Otherwise\" is the dark lamp, 1 − c. Chance is a die, 1 or 0. There is no if, no bracket and no nesting. One more key, again (🔁), repeats a line while its lamps stay lit, at most nine rounds, so every story ends.")
T("In symbols, a line is c · x, where x is its word of moves and c the product of its factors. The cell below states the rule as a function, for a line written as a list of factors and a list of moves.")
I('''
lineAsProduct[factors_List, moves_List] := Flatten[ConstantArray[moves, Min[Times @@ factors, 9]]]
{lineAsProduct[{2}, {"jump", "nya"}], lineAsProduct[{0}, {"nap"}], lineAsProduct[{}, {"heart"}], lineAsProduct[{2, 3}, {"run"}]}
''')
T("Read the four answers: ×2 plays the whole pair twice (jump, nya, jump, nya, not jump, jump, nya); ×0 makes the line vanish; a line with no factor is done once, because an empty product is 1; and ×2 ×3 is six times. The rest of this notebook is PyonKernel doing exactly this, with the factors read from picture keys and the lamps read from the stage.")

S("2. The keys")
T("Every key is a picture in the game and also a code point in Pyon's own block of the Unicode Private Use Area, U+E100 to U+E1FF, so that a story travels as a short string. Each key also has a printable stand-in (⤴ for jump, 💬 for にゃ) and the words a child or a grown-up might type for it, in English and Japanese. These are the kernel's tables, as deployed.")
keysblock = L(46, 80)
# the With list's "name = value," entries become top-level assignments
keysblock = keysblock.replace("  keys = {", "keys = {", 1)
keysblock = keysblock.replace("    {\"stop\", 16^^E133, \"🛑\", {\"stop\"}}},", "    {\"stop\", 16^^E133, \"🛑\", {\"stop\"}}};")
keysblock = keysblock.replace("  whoKeys = {", "whoKeys = {").replace("    {\"both\", 16^^E142, \"both\", {\"both\", \"ふたり\"}}},", "    {\"both\", 16^^E142, \"both\", {\"both\", \"ふたり\"}}};")
keysblock = keysblock.replace("  lampKeys = {", "lampKeys = {").replace("    {\"home\", 16^^E15A, \"🌑home\", {\"away\", \"おでかけ\"}, 0}},", "    {\"home\", 16^^E15A, \"🌑home\", {\"away\", \"おでかけ\"}, 0}};")
keysblock = keysblock.replace("  arrows = <|", "arrows = <|").replace("\"right\" -> {1, 0}|>,", "\"right\" -> {1, 0}|>;")
keysblock = keysblock.replace("  numberWords = <|", "numberWords = <|").replace("\"three\" -> 3|>,", "\"three\" -> 3|>;")
keysblock = keysblock.replace("  diceWords = {", "diceWords = {").replace("FromCharacterCode[16^^E153]},", "FromCharacterCode[16^^E153]};")
keysblock = keysblock.replace("  againWords = {", "againWords = {").replace("FromCharacterCode[16^^E154]},", "FromCharacterCode[16^^E154]};")
keysblock = keysblock.replace("  filler = {", "filler = {").replace("\"⚑\", \"👆\"}},", "\"⚑\", \"👆\"};")
keysblock = keysblock.replace("  (* the keys", "(* the keys").replace("  (* who acts", "(* who acts").replace("  (* the lamps", "(* the lamps")
I(keysblock)
T("The table below shows every key: its name, its code point, its stand-in, and its words. A lamp's last entry is its polarity: 1 for the lit lamp 💡, 0 for the dark lamp 🌑.")
I('''
Grid[Prepend[Join[
    {#[[1]], "U+" <> ToUpperCase[IntegerString[#[[2]], 16]], #[[3]], StringRiffle[#[[4]], ", "]} & /@ keys,
    {#[[1]], "U+" <> ToUpperCase[IntegerString[#[[2]], 16]], #[[3]], StringRiffle[#[[4]], ", "]} & /@ whoKeys,
    {#[[1]] <> If[#[[5]] == 1, " (lit)", " (dark)"], "U+" <> ToUpperCase[IntegerString[#[[2]], 16]], #[[3]], StringRiffle[#[[4]], ", "]} & /@ lampKeys],
   Style[#, Bold] & /@ {"key", "code point", "stand-in", "words"}],
 Frame -> All, Alignment -> Left, Background -> {None, {LightOrange, {None}}}]
''')
T("The limits make every story finite and small: at most 2000 characters, 12 lines, 12 moves a line, 9 times a line, 9 rounds of again, and 80 steps in all. In the deployed cell they are written into the code by With; here they are ordinary variables, so you may change them and see what happens.")
I('''
maxChars = 2000; maxLines = 12; maxTimes = 9; maxMoves = 12; maxSteps = 80;
version = "PyonKernel 2026-12-02 02:40 (its reader, run in this notebook)";
''')

S("3. Reading a line")
SS("3.1 Every way of writing a key")
T("The kernel first builds three lookup tables. word sends every way of writing a move or a who (its name, its stand-in, its code point and its words, in lower case) to the key's name. who does the same for Mochi, Onigiri and both. lamp sends every way of writing a lamp to a pair {name, polarity}. word is then joined with who, so that one lookup finds either. multiple names the two counters, twice and thrice. startCode is the two start flags, which are read and ignored. tokens is every way of writing any key, sorted longest first: section 3.2 says why. latinQ asks whether a string begins with a Latin letter.")
I(unindent(L(88, 98), 4))
I('''
{word["ぴょん"], word["⤴"], word[FromCharacterCode[16^^E110]], who["おにぎり"], lamp["💡near"], lamp["far"], Length[tokens], Take[tokens, 6]}
''')
T("Every spelling of jump leads to \"jump\": the Japanese word ぴょん, the stand-in ⤴ and the key's own code point U+E110. The bright lamp near is {\"near\", 1} and the word far is the dark lamp {\"near\", 0}. The first tokens are the longest.")
SS("3.2 readLine: the longest key first")
T("readLine walks along one line, from left to right, and sorts everything it meets into one of seven classes: numbers, moves, dice, again, lamps, unknown words, and who acts. At each place it tries, in order: spaces (skipped); a number written with digits (2, ×2, 2x, *3); every way of writing a key, longest first; and finally a whole word, which may be a number word (one, two, three), a filler word that is ignored (please, then, and), or else is unknown and kept for the notes.")
T("Longest first matters: 💡near must be read as one lamp, not as a stray bulb followed by the word near. The test with latinQ keeps Latin words whole: upstairs is not read as up followed by stairs. Note that only the moves keep their order; the numbers and lamps are collected, which is why they may stand anywhere in a line. The key stop is read and dropped, because it is the page's own button, not a move.")
I(unindent(L(101, 126), 4))
I('''
readLine /@ {"Mochi ×2 ⤴ 💬", "0 💤", "please jump twice and nap", "💡near 💬", "🔁 🌑wall →", "🎲 ❤", "upstairs ぴょん"}
''')
T("Read each answer as the kernel does. The first has the number 2, the moves jump and nya, and who is Mochi. The second has the number 0. The third, typed in words, is read the same way as keys: jump, the number 2, nap; please and and are filler. The fourth has one lamp, {\"near\", 1}. The fifth has again, the dark wall lamp, and right. The sixth has one die. In the last, upstairs is unknown and ぴょん is a jump.")

S("4. The stage and the lamps")
SS("4.1 The square")
T("When a story has arrows, the stage is a g × g grid of squares, (0, 0) at the bottom left; the game uses g = 6, with Mochi at (1, 1) and Onigiri at (4, 1). square reads a square written as \"x,y\" and keeps it on the grid. place moves one square along an arrow and Clips the result to the grid, so that at a wall the position does not change: the friend bumps and stays.")
I(unindent(L(129, 131), 4))
I('''
{square["2,3", 6, {1, 1}], square["9,9", 6, {1, 1}], place[{1, 1}, "right", 6], place[{5, 1}, "right", 6], place[{0, 0}, "down", 6]}
''')
SS("4.2 A lamp is read on the stage, now")
T("lampValue reads one lamp where the friends stand now. near is 1 when Mochi and Onigiri are side by side (one square apart along the grid, never diagonally) or on one square. wall is 1 when any of those acting has a coordinate 0 or g − 1. home is 1 when all of those acting stand where they began. The last line makes the dark lamp: 1 − c. Because the stage is read now, a lamp sees what the lines before it have done.")
I(unindent(L(133, 139), 4))
I('''
start = <|"mochi" -> {1, 1}, "onigiri" -> {4, 1}|>;
Grid[Prepend[Table[{ToString[at["mochi"]], ToString[at["onigiri"]],
     lampValue[{"near", 1}, at, {"mochi"}, 6, start], lampValue[{"near", 0}, at, {"mochi"}, 6, start],
     lampValue[{"wall", 1}, at, {"mochi"}, 6, start], lampValue[{"home", 1}, at, {"mochi"}, 6, start]},
    {at, {start, <|"mochi" -> {3, 1}, "onigiri" -> {4, 1}|>, <|"mochi" -> {5, 1}, "onigiri" -> {4, 1}|>, <|"mochi" -> {4, 2}, "onigiri" -> {4, 1}|>}}],
  Style[#, Bold] & /@ {"Mochi", "Onigiri", "💡near", "🌑near", "💡wall", "💡home"}], Frame -> All]
''')
T("At home, Mochi is far from Onigiri, so near is 0 and the dark near is 1. Two squares right, at (3, 1), Mochi is beside Onigiri: near is 1. At (5, 1) Mochi stands at the right wall. At (4, 2) Mochi is above Onigiri, side by side vertically, so near is 1. The two near lamps always add up to 1: that is how Pyon writes if … otherwise.")

S("5. Reading a story: pyonRead")
T("pyonRead is the whole reader. It splits the text at semicolons (at most 12 lines), reads each line with readLine, and then, line by line, in order:")
IT("remembers who acts: a line that names no one keeps the one before it, and the first line is Mochi's;")
IT("draws the dice for the line (RandomInteger[1, n] gives n draws of 0 or 1);")
IT("reads the lamps on the stage as it stands now;")
IT("multiplies: times = Times @@ numbers, and the line is played Min[9, times × dice × lamps] times;")
IT("for an again line, loops instead: while the dice and lamps read 1, play a round, then draw and read again; stop at the cap (nine, or the line's number), and mark the ceiling if the cap was reached with the lamps still lit;")
IT("plays each round with doRound: each move in order, moving every one who acts, and recording a step that says where both friends stand.")
T("It returns the kernel's answer: the lines as understood, every step, and notes in plain sentences. The pyon field writes each line back in stand-ins, so that a reader can check what was understood.")
I(unindent(L(142, 181), 4))
SS("5.1 Twice, and never")
I('''
r1 = pyonRead["⚑ ×2 ⤴ 💬; 0 💤;", 6, start];
{Lookup[r1["lines"], {"line", "who", "numbers", "times", "moves", "pyon"}], {#line, #round, #move} & /@ r1["steps"]}
''')
T("Line 1 is done twice, so its pair of moves gives four steps, in rounds 1, 1, 2, 2. Line 2 is multiplied by 0 and gives no step at all. The child can switch a line off without deleting it.")
SS("5.2 Who moves")
I('''
r2 = pyonRead["Mochi → →; Onigiri ↑ ↑;", 6, start];
{#line, #who, #move, #at["mochi"], #at["onigiri"]} & /@ r2["steps"] // Grid[#, Frame -> All] &
''')
T("Each step moves only the one acting. Who is remembered: a third line naming no one would still be Onigiri's. This is the answer to the question grown-ups ask most often, why does Onigiri never move? Onigiri moves only on lines that name it, or that follow one that does.")
SS("5.3 Near, or else")
I('''
r3a = pyonRead["Mochi →; 💡near 💬; 🌑near 💤;", 6, start];
r3b = pyonRead["Mochi → →; 💡near 💬; 🌑near 💤;", 6, start];
{{#line, #times, #lamps} & /@ Rest[r3a["lines"]], {#line, #times, #lamps} & /@ Rest[r3b["lines"]]}
''')
T("One step right leaves Mochi at (2, 1), two squares from Onigiri: near reads 0, so にゃ vanishes and the nap happens. Two steps right put Mochi at (3, 1), beside Onigiri: near reads 1, so にゃ happens and the nap vanishes. One extra arrow in line 1 decided which of the later lines happened. In lamps, lit names the key (True for 💡, False for 🌑) and value is what it read.")
SS("5.4 Sometimes: the dice")
I('''
SeedRandom[2026];
plays = Table[pyonRead["🎲 ❤;", 6, start]["lines"][[1, "dice"]], {12}]
''')
I('''
SeedRandom[1];
N[Mean[Flatten[Table[pyonRead["🎲 ❤;", 6, start]["lines"][[1, "dice"]], {2000}]]]]
''')
T("Twelve plays show runs of hearts and of nothing; two thousand plays come close to one half. SeedRandom makes this notebook give the same draws every time it is evaluated; the kernel itself draws afresh at every call.")
SS("5.5 Again: to the wall, and the dizzy ceiling")
I('''
r5a = pyonRead["🔁 🌑wall →;", 6, start];
r5b = pyonRead["🔁 💡home 💬;", 6, start];
{Lookup[r5a["lines"][[1]], {"times", "again", "ceiling"}], #at["mochi"] & /@ r5a["steps"], Lookup[r5b["lines"][[1]], {"times", "again", "ceiling"}], r5b["notes"]}
''')
T("To the wall: Mochi begins away from every wall, so the dark wall lamp reads 1. After each round it is read again; after round 4 Mochi stands at (5, 1), the right wall, and the loop stops by itself. No one wrote the number 4; the stage decided it. At home: にゃ does not move Mochi, so home stays lit, and the loop stops at the ceiling of nine rounds. ceiling is True, and the note says Mochi is dizzy.")
I('''
r5c = pyonRead["🔁 ×3 💡home 💬;", 6, start];
Lookup[r5c["lines"][[1]], {"numbers", "times", "ceiling"}]
''')
T("A number in an again line is its own cap: again ×3 stops after three rounds. It was asked for, so it is not a ceiling, and no one is dizzy.")
SS("5.6 Code points, stand-ins and words are one language")
I('''
cp = FromCharacterCode[{16^^E101, 32, 16^^E154, 32, 16^^E159, 32, 16^^E117, 59}];
{pyonRead[cp, 6, start]["steps"] === r5a["steps"], pyonRead["again middle right;", 6, start]["steps"] === r5a["steps"], pyonRead["もういちど まんなか みぎ;", 6, start]["steps"] === r5a["steps"]}
''')
T("The story the page sends (code points), the same story in stand-ins, in English words and in Japanese words all give the same steps.")

S("6. Watching a story")
T("The steps say where both friends stand after every move, so the stage can be drawn at any step without remembering the ones before it. The functions below draw the square, Mochi (a round rice cake with cat ears) and Onigiri (a rice ball in a seaweed coat), and a caption for each step.")
I('''
mochiG[{x_, y_}] := {EdgeForm[{GrayLevel[0.45], AbsoluteThickness[1]}], RGBColor["#f3e3c8"],
   Triangle[{{x + 0.22, y + 0.62}, {x + 0.30, y + 0.86}, {x + 0.42, y + 0.68}}], Triangle[{{x + 0.78, y + 0.62}, {x + 0.70, y + 0.86}, {x + 0.58, y + 0.68}}],
   Disk[{x + 0.5, y + 0.44}, 0.32], EdgeForm[], Black, Disk[{x + 0.40, y + 0.48}, 0.045], Disk[{x + 0.60, y + 0.48}, 0.045],
   RGBColor["#ff9aa8"], Disk[{x + 0.30, y + 0.38}, {0.06, 0.035}], Disk[{x + 0.70, y + 0.38}, {0.06, 0.035}]};
onigiriG[{x_, y_}] := {EdgeForm[{GrayLevel[0.6], AbsoluteThickness[1]}], White,
   Triangle[{{x + 0.24, y + 0.70}, {x + 0.30, y + 0.90}, {x + 0.40, y + 0.74}}], Triangle[{{x + 0.76, y + 0.70}, {x + 0.70, y + 0.90}, {x + 0.60, y + 0.74}}],
   FilledCurve[BSplineCurve[{{x + 0.5, y + 0.86}, {x + 0.9, y + 0.86}, {x + 0.92, y + 0.12}, {x + 0.08, y + 0.12}, {x + 0.1, y + 0.86}, {x + 0.5, y + 0.86}}]],
   EdgeForm[], RGBColor["#1f3b2d"], Rectangle[{x + 0.28, y + 0.14}, {x + 0.72, y + 0.36}], RGBColor["#ff8c1a"], Disk[{x + 0.5, y + 0.25}, 0.04],
   Black, Disk[{x + 0.40, y + 0.55}, 0.04], Disk[{x + 0.60, y + 0.55}, 0.04]};
stage[at_Association, g_Integer, caption_String] := Graphics[{
    {RGBColor["#f7f2ff"], Rectangle[{0, 0}, {g, g}]}, {RGBColor["#d9ccf2"], Table[Line[{{i, 0}, {i, g}}], {i, 0, g}], Table[Line[{{0, j}, {g, j}}], {j, 0, g}]},
    onigiriG[at["onigiri"]], mochiG[at["mochi"]], Text[Style[caption, 12, GrayLevel[0.25]], {g/2, g + 0.45}]},
   PlotRange -> {{-0.05, g + 0.05}, {-0.05, g + 0.8}}, ImageSize -> 260];
frames[res_Association] := Prepend[
   stage[#at, res["grid"], "line " <> ToString[#line] <> " · round " <> ToString[#round] <> " · " <> #move] & /@ res["steps"],
   stage[res["start"], res["grid"], "the start"]];
''')
I('''
Row[{stage[start, 6, "the start"], Last[frames[r2]]}, "  "]
''')
T("Use the slider to play a story step by step. Again to the wall:")
I('''
Manipulate[frames[r5a][[k]], {{k, 1, "step"}, 1, Length[frames[r5a]], 1, Appearance -> "Labeled"}, SaveDefinitions -> True]
''')
T("Write your own story in the box and play it. Try: Onigiri → → ↑; near ❤; both ↑ ↑; 🔁 🌑wall ←;")
I('''
Manipulate[With[{res = pyonRead[story, 6, <|"mochi" -> {1, 1}, "onigiri" -> {4, 1}|>]},
   Column[{frames[res][[Min[k, Length[frames[res]]]]], Style[StringRiffle[#pyon & /@ res["lines"], "  "], 12], Style[StringRiffle[res["notes"], " "], 11, Gray]}]],
 {{story, "Mochi → →; near 💬; Onigiri ↑ ↑; 🔁 🌑wall ↑;", "story"}, InputField[#, String, FieldSize -> 36] &},
 {{k, 1, "step"}, 1, 30, 1, Appearance -> "Labeled"}, SaveDefinitions -> True]
''')

S("7. The algebra, checked")
T("Lines joined by \"then\" form a monoid: joining is associative, the empty line is its identity, and order matters. The numbers act on it as powers: 0·x is the empty line, 1·x = x, (m + n)·x = m·x + n·x and m·(n·x) = (mn)·x. In Kozen's Kleene algebra with tests, a lamp is a test b, the dark lamp its complement, and the pair of lines \"ℓ x; (1 − ℓ) y\" is bx + b̄y. Again is the guarded loop (bx)*b̄, cut off at nine rounds. The cells below check these laws on the kernel's own reader, by comparing the moves it plays.")
I('''
movesOf[t_String] := #move & /@ pyonRead[t, 6, start]["steps"];
{movesOf["×2 ⤴; ×3 ⤴;"] === movesOf["⤴; ⤴; ⤴; ⤴; ⤴;"],
 movesOf["×2 ×3 ⤴;"] === movesOf["⤴; ⤴; ⤴; ⤴; ⤴; ⤴;"],
 movesOf["0 ⤴;"] === {},
 movesOf["⤴; 💬; ❤;"] === Join[movesOf["⤴;"], movesOf["💬;"], movesOf["❤;"]],
 movesOf["⤴ 💬;"] =!= movesOf["💬 ⤴;"]}
''')
T("The five checks, in order: (2 + 3)·x is five jumps; 2·(3·x) is six; 0·x is empty; joining is associative (a story is its lines in order); and joining does not commute, so this is a monoid and not a semiring.")
I('''
Table[With[{r = pyonRead[t, 6, start]}, Total[#times & /@ Rest[r["lines"]]]],
 {t, {"Mochi →; 💡near 💬; 🌑near 💤;", "Mochi → →; 💡near 💬; 🌑near 💤;", "Mochi → → ↑; 💡near 💬; 🌑near 💤;", "Mochi ↑ ↑ ↑; 💡near 💬; 🌑near 💤;"}}]
''')
T("Whatever the stage, exactly one of the two lines \"💡near x; 🌑near y\" happens: the total is always 1.")
I('''
Table[Length[pyonRead["🔁 ×" <> ToString[n] <> " 💬;", 6, start]["steps"]], {n, 1, 3}] ~Join~ {Length[pyonRead["🔁 💬;", 6, start]["steps"]]}
''')
T("An again line with no lamp is the star 1 + x + x² + … cut at its number or at nine: one, two and three rounds, and nine.")

S("8. The kernel around the reader")
T("Everything above is the part of PyonKernel that reads stories. The deployed cell wraps it in four more pieces, shown here in the grey Code style for reading only: they are never evaluated in this notebook.")
SS("8.1 The account guard")
T("Before anything is written, the cell asks where the name PyonKernel would resolve. Anywhere but the CCN Cloud account ccn, it returns a refusal and writes nothing. PyonKernel is called by a public page, so it lives only in the account that holds what the public reaches.")
C(L(37, 41) + "\n  …")
SS("8.2 The web API")
T("APIFunction declares the six parameters a call may send, with their types and defaults: mode, the text (or text_b64, the text as UTF-8 in base 64, which is how the page sends code points safely), the grid, and the two starting squares. The answer is sent as JSON.")
C(L(81, 85) + "\n    …")
SS("8.3 The door: the Origin header")
T("origin reads the Origin header the browser sent, or \"\" when there is no browser. A call is admitted from Pyon's own pages (https://lossofgenerality.github.io) or from no browser at all, such as curl or this notebook's own URLRead, and refused from any other web page.")
C(unindent(L(194, 195), 4))
SS("8.4 The two modes")
T("ping says what is deployed and the limits; read is the only other mode. The grid is clipped to 3 to 12 whatever is asked. clean and keyOf, used only by ping, report whether two key objects exist, true or false, never their contents; nothing in this release uses a key.")
C(unindent(L(197, 210), 2))
T("Once deployed, nothing in the cell writes to the CCN Cloud. The kernel is stateless: it keeps nothing between calls, so a call is a function of the story, the grid and the two starting squares, apart from the dice.")

S("9. The live kernel, read only")
T("This section calls the live PyonKernel in the CCN Cloud, exactly as the game's page does, and compares its steps with this notebook's. It reads only. It needs the network.")
I('''
pyonLive[t_String] := ImportString[URLRead[HTTPRequest["https://www.wolframcloud.com/obj/ccn/PyonKernel",
     <|"Method" -> "POST", "Body" -> {"mode" -> "read", "text_b64" -> BaseEncode[StringToByteArray[t, "UTF-8"]], "grid" -> "6", "mochi_at" -> "1,1", "onigiri_at" -> "4,1"}|>]]["Body"], "RawJSON"];
ping = ImportString[URLRead[HTTPRequest["https://www.wolframcloud.com/obj/ccn/PyonKernel", <|"Method" -> "POST", "Body" -> {"mode" -> "ping"}|>]]["Body"], "RawJSON"];
KeyTake[ping, {"kernel", "release", "public", "limits"}]
''')
I('''
sameSteps[t_String] := With[{live = pyonLive[t], here = pyonRead[t, 6, start]},
   ({#line, #round, #move, #at["mochi"], #at["onigiri"]} & /@ live["steps"]) === ({#line, #round, #move, #at["mochi"], #at["onigiri"]} & /@ here["steps"])];
AssociationMap[sameSteps, {"⚑ ×2 ⤴ 💬; 0 💤;", "Mochi → →; Onigiri ↑ ↑;", "Mochi →; 💡near 💬; 🌑near 💤;", "Mochi → →; 💡near 💬; 🌑near 💤;", "🔁 🌑wall →;", "🔁 💡home 💬;"}]
''')
T("Every deterministic story gives the same steps, rounds and squares in the CCN Cloud and in this notebook: one reader, one truth.")

S("10. Where to go next")
T("The paper, paper/pyon-paper.pdf, gives the algebra, the phone screens, the safety design and the references; docs/how-pyon-reads.md reads the same five stories key by key; docs/api.md lists every field of the kernel's answer; docs/user-guide.md explains the rules for parents. All are in GitHub ccn-pyon.")
T("© Computational Classnotes · CC BY-NC-SA 4.0")

def wl(s): return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
out = "{" + ",\n".join("{" + wl(a) + "," + wl(b) + "}" for a, b in cells) + "}"
pathlib.Path("spec.txt").write_text(out, encoding="utf-8")
print(len(cells), "cells;", sum(1 for a,_ in cells if a=="Input"), "input;", len(out), "chars")
