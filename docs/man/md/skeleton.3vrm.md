# skeleton(3vrm)

## NAME

skeleton — the bones: 19 humanoid, and the tail's and ears' own

## SYNOPSIS

```
skeleton(s, tail=False, ears=())
```

## DESCRIPTION

The bones as (name, parent, world position). VRM 1.0 requires hips, spine, head, both upper and lower arms, hands, upper and lower legs and feet; chest, neck and toes are added. The tiny stub feet hang on the foot bones. The creatures have no arms in their drawings, so the arm bones sit inside the body and carry nothing. With tail, Mochi's tail1, tail2, tail3 and tail_end; for each ear, a bone and an end. The avatar's left is +X.

## PARAMETERS

s: the scale; 1 for 0.64 m tall.
tail: True for Mochi's tail bones.
ears: [(name, base, tip), …], from the creature's ears.

## RETURN VALUE

[(name, parent, (x, y, z)), …].

## SEE ALSO

add_skeleton, y_weights

## SOURCE

tools/make-vrm.py, line 191

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
