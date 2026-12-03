# GLB(3vrm)

## NAME

GLB — a binary glTF 2.0 file being built

## SYNOPSIS

```
GLB()
```

## DESCRIPTION

Holds the file's JSON (j) and its one binary buffer (bin). Arrays go into the buffer through view() and acc(); the thumbnail through image(); write() puts it all on disk.

## INNER HELPERS

Defined inside it, and documented here: __init__.

## SEE ALSO

view, acc, image, write

## SOURCE

tools/make-vrm.py, line 417

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
