# vrmEllipsoid(3vrmwl)

## NAME

vrmEllipsoid — a sphere stretched, turned and moved

## SYNOPSIS

```
vrmEllipsoid[c, r] · vrmEllipsoid[c, r, rot, nu, nv]
```

## DESCRIPTION

The unit sphere scaled by the radii r, turned by rot (IdentityMatrix[3] by default) and moved to the centre c. The normals are divided by r (the rule for normals under scaling), turned, and normalised. Mochi's body, the eyes, highlights, cheeks, mouths, feet and the orange dot are ellipsoids.

## RETURN VALUE

{v, n, i}.

## SEE ALSO

vrmSphere, vrmRotTo, ellipsoid(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 21 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
