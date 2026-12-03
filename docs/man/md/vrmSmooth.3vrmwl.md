# vrmSmooth(3vrmwl)

## NAME

vrmSmooth — a smooth curve through a few points

## SYNOPSIS

```
vrmSmooth[pts, rads] · vrmSmooth[pts, rads, k]
```

## DESCRIPTION

A Catmull-Rom curve through the points with k steps (8 by default) between each two, the radii eased the same way: six points become Mochi's tail.

## RETURN VALUE

{points, radii}, ready for vrmTube.

## SEE ALSO

vrmTube, smooth(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 43 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
