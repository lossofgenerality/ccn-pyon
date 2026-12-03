# add_materials(3vrm)

## NAME

add_materials — one toon material per colour of the creature

## SYNOPSIS

```
add_materials(g, C)
```

## DESCRIPTION

The body, feet and nori get a 4.5 mm outline: the body's and feet's in the drawing's line colour, the nori's a darker tone of its own; the eyes, cheeks and mouth none.

## PARAMETERS

g: the GLB.
C: the creature's colours.

## RETURN VALUE

{colour key: material index}.

## SEE ALSO

mtoon, build

## SOURCE

tools/make-vrm.py, line 476

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
