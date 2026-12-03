# expressions(3vrm)

## NAME

expressions — VRM's 13 preset expressions, as mixtures of the morph targets

## SYNOPSIS

```
expressions(cr, face_node)
```

## DESCRIPTION

blink, blinkLeft, blinkRight; the five mouth shapes of lip sync, aa, ih, ee, ou, oh; happy (which blocks blinking while it shows), surprised, relaxed, sad, angry. Each lists the face's targets and their weights.

## PARAMETERS

cr: the creature; face_node: the Face mesh's node.

## RETURN VALUE

The expressions' preset dict, for VRMC_vrm.

## INNER HELPERS

Defined inside it, and documented here: binds.

## SEE ALSO

targets_for_face, build

## SOURCE

tools/make-vrm.py, line 547

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
