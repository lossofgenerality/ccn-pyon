# vrmLathe(3vrmwl)

## NAME

vrmLathe — a body of revolution, as a potter turns it

## SYNOPSIS

```
vrmLathe[profile, origin, axis] · vrmLathe[profile, origin, axis, segs]
```

## DESCRIPTION

Turns a profile of {radius, height} pairs round the axis that starts at origin, in segs slices (24 by default); the normals come from the profile's slope. Each ear is one; Mochi's has a smaller pink one inside.

## RETURN VALUE

{v, n, i}.

## SEE ALSO

vrmRotTo, lathe(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 35 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
