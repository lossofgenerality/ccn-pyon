# vrmAddSkeleton(3vrmwl)

## NAME

vrmAddSkeleton — the nodes, the bones and the skin

## SYNOPSIS

```
vrmAddSkeleton[g, cr]
```

## DESCRIPTION

A root node named after the creature; a node per bone with its translation from its parent; children lists; the skin with every bone as a joint and its inverse bind matrix.

## RETURN VALUE

{names, positions, node index of each bone, joint index of each bone}.

## SEE ALSO

vrmSkeleton, add_skeleton(3vrm)

## SOURCE

tools/ff_makevrm.nb: line 304 of its cells one after another (docs/man/src/ff_makevrm-cells.txt)

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
