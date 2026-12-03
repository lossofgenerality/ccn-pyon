# stage(3vrmfig)

## NAME

stage — a .vrm of one stage of a creature

## SYNOPSIS

```
stage(cr, keep, name, work)
```

## DESCRIPTION

Writes the creature with only the parts whose names begin with one of `keep`, such as ["Body", "Foot", "Ear"]: the pictures of Mochi and Onigiri part by part.

## PARAMETERS

cr: the creature; keep: name beginnings; name: the file's name; work: the folder.

## RETURN VALUE

The file's name.

## SEE ALSO

single, build(3vrm)

## SOURCE

tools/vrm-figures.py, line 119

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
