# vrmYWeights(3vrmwl)

## NAME

vrmYWeights — a body's skin, by height

## SYNOPSIS

```
vrmYWeights[v, s]
```

## DESCRIPTION

One <|bone -> weight|> per vertex: the hips below 0.10 m, the head above 0.44 m, and between them two neighbouring bones of hips, spine, chest and head blended by a smoothstep.

## SEE ALSO

vrmTailWeights, y_weights(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 77 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
