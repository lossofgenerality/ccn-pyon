# artOf(3pyon)

## NAME

artOf — the picture of a key for whoever acts

## SYNOPSIS

```
artOf(id, who = "mochi")
```

## DESCRIPTION

Keys that show a creature (filled into KEY_FORMS by tools/build.py) come in a form for Mochi, one for Onigiri and one for both; the others are the same for all. The keys therefore show who acts.

## PARAMETERS

id: the key, such as "jump".
who: "mochi", "onigiri" or "both"; Mochi by default.

## RETURN VALUE

The id of the picture to use, such as "jump-onigiri".

## SEE ALSO

tile, keyArt, keyButton

## SOURCE

src/pyon.html, line 506

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
