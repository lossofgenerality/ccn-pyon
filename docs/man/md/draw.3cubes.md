# draw(3cubes)

## NAME

draw — draw the level, cube by cube

## SYNOPSIS

```
draw()
```

## DESCRIPTION

Sets the scene's view to fit the level; dashes the outline of every empty floor square, so that the whole lattice shows; then draws the rows from the farthest to the nearest and, in each, the stacks from left to right: for every cube its front and right faces, in golden bands, and for every stack its top face, coloured by height (grass, mint, gold, pink), the meadow's in green with tulips. A Shizuku flower stands on its top face. After each stack an empty group is left for the creature, so that it stands in front of its own cube and behind the next. The meadow's name, the Gloom's layer and the creature are made last.

## RETURN VALUE

Nothing.

## SEE ALSO

P, placeHero, drawGloom, load

## SOURCE

src/cubes.html, line 153

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
