# vrmAddMeshes(3vrmwl)

## NAME

vrmAddMeshes — the Body and Face meshes, skinned, the face with its expressions

## SYNOPSIS

```
vrmAddMeshes[g, cr, mats, jindex]
```

## DESCRIPTION

One primitive per material in the order the parts first use them; positions (with bounds), normals, joints, weights and triangles; for the Face, the seven morph targets as position differences (zeros for the parts a target leaves still).

## RETURN VALUE

{face node or None, mesh nodes}.

## SEE ALSO

vrmTopFour, vrmAccessor, add_meshes(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 318 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
