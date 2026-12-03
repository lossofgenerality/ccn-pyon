# vrmDarker(3vrmwl)

## NAME

vrmDarker — a colour made darker

## SYNOPSIS

```
vrmDarker["#rrggbb"] · vrmDarker["#rrggbb", f]
```

## DESCRIPTION

Multiplies each channel by f (0.82 by default), rounds down, and writes it back with IntegerString[ , 16, 2]: the shade side of a toon material, or an outline colour.

## RETURN VALUE

The darker colour, as "#rrggbb".

## SEE ALSO

vrmLin, vrmAddMaterials, darker(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 6 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
