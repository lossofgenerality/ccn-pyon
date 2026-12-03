# linesFromText(3pyon)

## NAME

linesFromText — Pyon text back into the strip

## SYNOPSIS

```
linesFromText(text)
```

## DESCRIPTION

Turns Pyon's code points, line by line, into lines of the strip (at most four, each at most six tiles); ⚑, 🛑 and ; are passed over. Used for a story in the link (#story=…) and, later, for programs kept in slots.

## PARAMETERS

text: Pyon text.

## RETURN VALUE

An array of lines, never empty.

## SEE ALSO

storyText, storyLink

## SOURCE

src/pyon.html, line 907

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
