# kernel(3pyon)

## NAME

kernel — call PyonKernel with any mode

## SYNOPSIS

```
kernel(params)
```

## DESCRIPTION

Posts the parameters and returns the JSON answer. Used by program spaces, which are not in this release.

## PARAMETERS

params: the form fields, such as { mode: "list", space }.

## RETURN VALUE

A promise of the answer.

## ERRORS AND MESSAGES

Throws with the kernel's own message when the answer is not 200 or is a Failure.

## SEE ALSO

openSpace, slotPressed, readInCloud

## SOURCE

src/pyon.html, line 900

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
