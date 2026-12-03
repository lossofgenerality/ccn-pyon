# build(3vrm)

## NAME

build — the whole avatar

## SYNOPSIS

```
build(cr, thumb=None)
```

## DESCRIPTION

Materials, skeleton and skin, meshes; then VRMC_vrm (meta and licence with the thumbnail, the humanoid bones, first person with the face hidden from the wearer's own camera, look-at from between the eyes, the expressions) and VRMC_springBone. The output is byte for byte the same each time for the same input.

## PARAMETERS

cr: the creature, from mochi() or onigiri() (or a stage of one).
thumb: the thumbnail's PNG bytes; none by default.

## RETURN VALUE

A GLB, ready to write().

## SEE ALSO

main, add_meshes, expressions

## SOURCE

tools/make-vrm.py, line 588

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
