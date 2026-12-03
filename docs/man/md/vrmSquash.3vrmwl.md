# vrmSquash(3vrmwl)

## NAME

vrmSquash — scale and lift vertices: the tool of every expression

## SYNOPSIS

```
vrmSquash[v, c, {sx, sy, sz}] · vrmSquash[v, c, {sx, sy, sz}, dy]
```

## DESCRIPTION

Each vertex scaled about c and lifted by dy (0 by default).

## EXAMPLE

```
vrmSquash[eye["V"], c, {1, .08, 1}, -.012]    (* an eye squashed flat and lowered: a blink *)
```

## SEE ALSO

vrmFaceTargets, squash(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 62 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
