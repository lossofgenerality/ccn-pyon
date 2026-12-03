# write(3vrm)

## NAME

write — write the .glb (.vrm) file

## SYNOPSIS

```
g.write(path)
```

## DESCRIPTION

A 12-byte header ("glTF", version 2, total length), the JSON chunk padded with spaces to 4 bytes, and the binary chunk padded with zeros to 4 bytes, each chunk with its length and type, written with Python's struct and json.

## PARAMETERS

path: the file.

## SEE ALSO

GLB

## SOURCE

tools/make-vrm.py, line 449

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
