# vrmSkeleton(3vrmwl)

## NAME

vrmSkeleton — the bones: 19 humanoid, and the tail's and ears' own

## SYNOPSIS

```
vrmSkeleton[s] · vrmSkeleton[s, tail, ears]
```

## DESCRIPTION

{name, parent, position} for each bone, the parent None for the hips: hips, spine, chest, neck, head; for each side the upper and lower leg, foot, toes, upper and lower arm and hand (the arms inside the body, carrying nothing; the stub feet on the feet); with tail True, tail1 to tail_end; for each {name, base, tip} of ears, a bone and its end. s scales the whole.

## SEE ALSO

vrmAddSkeleton, skeleton(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 67 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
