# load(3cubes)

## NAME

load — open a level

## SYNOPSIS

```
load(i, keep)
```

## DESCRIPTION

Reads the level's rows: '.' is sky, 1 to 4 a stack of that height, a to d the same with a Shizuku flower; the last row is the meadow. Gives three hearts, names the level, draws it and shows its tip.

## PARAMETERS

i: the level, from 0.
keep: true to keep the lines written (Try again); false for a new level.

## RETURN VALUE

Nothing.

## SEE ALSO

draw, reset, menu

## SOURCE

src/cubes.html, line 305

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
