# place(3kernel)

## NAME

place — where one arrow takes a creature

## SYNOPSIS

```
place(at_List, move_String, g_Integer)
```

## DESCRIPTION

One square up, down, left or right, clipped to the grid: at a wall the creature stays, and pyonRead() marks it as bumped.

## PARAMETERS

at: {x, y}.
move: "up", "down", "left" or "right".
g: the size of the grid.

## RETURN VALUE

The new square.

## SEE ALSO

pyonRead

## SOURCE

kernel/ff_pyonkernel.nb: line 131 of the kernel's one cell

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
