# B(3manga)

## NAME

B — a speech bubble

## SYNOPSIS

```
B(t, pos, cls = 'tl')
```

## PARAMETERS

t: the words, in HTML; <small> for the Japanese under the English.
pos: where it is drawn first (letter() then moves it to the nearest free place).
cls: its tail: "tl", "tr" or "tu"; "tn0" for none. letter() points it at the speaker.

## RETURN VALUE

The bubble's HTML.

## SEE ALSO

TH, SH, grow, letter

## SOURCE

src/manga.html, line 197

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
