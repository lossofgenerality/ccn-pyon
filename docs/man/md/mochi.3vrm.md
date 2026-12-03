# mochi(3vrm)

## NAME

mochi — Mochi, part by part

## SYNOPSIS

```
mochi(s=1.0)
```

## DESCRIPTION

The body (an ellipsoid skinned by height); the two stub feet on the foot bones; the ears (lathes leaning out, with pink insides) on their own bones; the tail (six points made smooth, a tube thinning to its tip) on its three bones; the face on the head: eyes with highlights laid on the body, cheeks, a smile, and a mouth 2 mm tall that the expressions open. Colours from Pyon's LOOKS.mochi.

## PARAMETERS

s: the scale; 1 for 0.64 m tall.

## RETURN VALUE

The creature, a dict: name, colours, parts, bones, targets, springs, eyes_y, height.

## INNER HELPERS

Defined inside it, and documented here: tail_w.

## SEE ALSO

onigiri, build, targets_for_face

## SOURCE

tools/make-vrm.py, line 229

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
