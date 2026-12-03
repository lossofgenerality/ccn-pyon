# say(3release)

## NAME

say — a small notice at the top of the page

## SYNOPSIS

```
say(text, ms = 4000)
```

## DESCRIPTION

Shows the text in the status line (made the first time it is needed), for a few seconds; a tap takes it away. Screen readers read it politely.

## PARAMETERS

text: the notice; line breaks are kept.
ms: how long it stays; 4000 by default.

## RETURN VALUE

Nothing.

## SEE ALSO

install, reinstall, check

## SOURCE

src/release.js, line 19

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
