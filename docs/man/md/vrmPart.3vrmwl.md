# vrmPart(3vrmwl)

## NAME

vrmPart — one piece of a creature, as an Association

## SYNOPSIS

```
vrmPart[name, mat, {v, n, i}, bones] · vrmPart[name, mat, {v, n, i}, bones, mesh]
```

## DESCRIPTION

<|"name", "mat", "mesh", "V", "N", "I", "bones", "morphs"|>. mat is a key of the creature's colours; mesh is "body" (by default) or "face"; bones is a bone's name, or a function from the vertices to one <|bone -> weight|> per vertex; "morphs" starts empty and is filled by vrmWithMorphs.

## SEE ALSO

vrmWithMorphs, vrmAddMeshes, Part(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 57 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
