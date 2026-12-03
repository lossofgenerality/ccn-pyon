# vrmMesh(3vrmwl)

## NAME

vrmMesh — a part as a GraphicsComplex

## SYNOPSIS

```
vrmMesh[p] · vrmMesh[p, opts]
```

## DESCRIPTION

GraphicsComplex[p["V"], Polygon[p["I"] + 1], VertexNormals -> p["N"], opts]: the + 1 because Wolfram counts list positions from 1 and glTF from 0.

## SEE ALSO

vrmDraw, vrmDrawWeights

## SOURCE

tools/ff_makevrm.nb: line 206 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
