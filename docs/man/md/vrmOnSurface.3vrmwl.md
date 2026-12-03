# vrmOnSurface(3vrmwl)

## NAME

vrmOnSurface — a point on the front of Mochi's body, and its normal

## SYNOPSIS

```
vrmOnSurface[cx, cy, rx, ry, rz, x, y] · vrmOnSurface[cx, cy, rx, ry, rz, x, y, out]
```

## DESCRIPTION

The point of the ellipsoid's front above (x, y), lifted out along the normal by out (4 mm by default), and the unit normal there: where an eye, a cheek or the mouth is laid.

## RETURN VALUE

{point, normal}.

## SEE ALSO

vrmMochi, on_surface(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 58 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
