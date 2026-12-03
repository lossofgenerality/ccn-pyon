# y_weights(3vrm)

## NAME

y_weights — the body's skin, by height

## SYNOPSIS

```
y_weights(V, s)
```

## DESCRIPTION

Each vertex follows the hips at the bottom, then the spine, the chest and the head, each band blended into the next by a smoothstep, so that a round body bends softly when the avatar leans.

## PARAMETERS

V: the vertices.
s: the scale.

## RETURN VALUE

[{bone: weight}, …], one per vertex, the weights summing to 1.

## SEE ALSO

skeleton, add_meshes

## SOURCE

tools/make-vrm.py, line 211

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
