# draw(3pyon)

## NAME

draw — draw the strip

## SYNOPSIS

```
draw(view = lines, mark = cur, faded = [])
```

## DESCRIPTION

Draws the lines one under another: ⚑ at the start of the first line, then who, lamps, numbers and moves, then empty places up to six. The current line is marked; lines that will not happen are faded. When the strip itself is drawn, the Pyon text and the keypad follow it.

## PARAMETERS

view: the lines to draw; the strip by default (a story read from phrases draws its own).
mark: the line to mark as current.
faded: the indices of the lines to fade.

## RETURN VALUE

Nothing.

## SEE ALSO

tile, showText, keyArt

## SOURCE

src/pyon.html, line 525

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
