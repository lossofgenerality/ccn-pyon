# keyOf(3kernel)

## NAME

keyOf — read a key object, whatever it holds

## SYNOPSIS

```
keyOf(path_String)
```

## DESCRIPTION

Reads the cloud object; a string is taken as it is, and from an association or a list the longest string is taken. Pyon 1.0a1 uses no keys: ping only says whether the objects exist.

## PARAMETERS

path: the object's name, such as "Pyon/passkey".

## RETURN VALUE

The key, cleaned, or "".

## SEE ALSO

clean, PyonKernel

## SOURCE

kernel/ff_pyonkernel.nb: line 185 of the kernel's one cell

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
