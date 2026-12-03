# glb_diagram(3vrmfig)

## NAME

glb_diagram — a picture of a .glb file's layout, with its real sizes

## SYNOPSIS

```
glb_diagram(out, vrm_path)
```

## DESCRIPTION

Reads the file's chunk lengths and draws the header, the JSON chunk and the binary chunk, with what each holds.

## PARAMETERS

out: the picture; vrm_path: the .vrm to measure.

## SEE ALSO

write(3vrm)

## SOURCE

tools/vrm-figures.py, line 168

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
