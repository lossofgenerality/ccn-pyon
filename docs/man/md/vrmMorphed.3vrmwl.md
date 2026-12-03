# vrmMorphed(3vrmwl)

## NAME

vrmMorphed — the parts with expression weights applied

## SYNOPSIS

```
vrmMorphed[cr, <|target -> weight, …|>]
```

## DESCRIPTION

Each part with morphs moves to V + Σ weight (target − V), as an avatar program mixes the morph targets.

## EXAMPLE

```
vrmDraw[mochi, vrmMorphed[mochi, <|5 -> 1, 3 -> .4|>]]    (* happy *)
```

## SEE ALSO

vrmFaceTargets, vrmExpressions

## SOURCE

tools/ff_makevrm.nb: line 216 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
