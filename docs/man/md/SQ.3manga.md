# SQ(3manga)

## NAME

SQ — the square of six by six, drawn

## SYNOPSIS

```
SQ(actors, paws = [], opt = {})
```

## DESCRIPTION

The Pyon square with the creatures on it, paw prints, home squares and walls; columns and rows count from 0 at the top left.

## PARAMETERS

actors: [pose, column, row, size?] for each creature.
paws: [column, row, colour?] for each paw print.
opt.home: the home squares; opt.wall: walls, [column, row, "r" or "l"]; opt.n: the size; 6 by default.

## RETURN VALUE

The SVG.

## SEE ALSO

CUBES

## SOURCE

src/manga.html, line 220

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
