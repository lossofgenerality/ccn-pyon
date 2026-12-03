# vrmDraw(3vrmwl)

## NAME

vrmDraw — draw parts in their colours

## SYNOPSIS

```
vrmDraw[cr, parts] · vrmDraw[cr, parts, opts]
```

## DESCRIPTION

Graphics3D of the parts, each in its colour from the creature's colours; options given here come before vrmCamera's.

## EXAMPLE

```
vrmDraw[mochi, vrmByName[mochi, {"Body", "Foot"}]]
```

## SEE ALSO

vrmByName, vrmMorphed, vrmSheet

## SOURCE

tools/ff_makevrm.nb: line 207 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
