# vrmFaceTargets(3vrmwl)

## NAME

vrmFaceTargets — the face's seven morph targets

## SYNOPSIS

```
vrmFaceTargets[face, smile, mouth, s, closed]
```

## DESCRIPTION

0 blinkL, 1 blinkR, 2 mouthOpen, 3 mouthWide, 4 mouthRound, 5 happyEyes, 6 wideEyes, each a part's vertex positions in that expression. face lists {side, centre, eye, highlight or None}; closed is True for Onigiri's arched eyes, which are lowered, raised or stretched instead.

## RETURN VALUE

<|part's name -> <|target -> vertices|>|>.

## SEE ALSO

vrmWithMorphs, vrmSquash, targets_for_face(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 180 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
