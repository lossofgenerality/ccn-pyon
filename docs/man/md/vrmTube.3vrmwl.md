# vrmTube(3vrmwl)

## NAME

vrmTube — a tube along a path, with round ends

## SYNOPSIS

```
vrmTube[path, rad] · vrmTube[path, rad, sides, caps]
```

## DESCRIPTION

A ring of sides + 1 vertices (12 sides by default) round each point of the path, square to its direction, the ring's frame carried from point to point (parallel transport) so that the tube never twists; the rings joined facing outwards; with caps (True by default) a small ball at each end. rad is one radius or one per point. Mochi's tail, both smiles and Onigiri's closed eyes are tubes.

## RETURN VALUE

{v, n, i}.

## SEE ALSO

vrmSmooth, tube(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 24 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
