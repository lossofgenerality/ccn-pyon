# darker(3vrm)

## NAME

darker — a colour made darker

## SYNOPSIS

```
darker(h, f=.82)
```

## DESCRIPTION

Multiplies each channel of '#rrggbb' by f: the shade side of a toon material, or an outline colour.

## PARAMETERS

h: the colour.
f: the factor; 0.82 by default.

## RETURN VALUE

The darker colour, as '#rrggbb'.

## SEE ALSO

lin, add_materials

## SOURCE

tools/make-vrm.py, line 49

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
