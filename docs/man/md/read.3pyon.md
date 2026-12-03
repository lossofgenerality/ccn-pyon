# read(3pyon)

## NAME

read — read a story, in the CCN Cloud or in the page

## SYNOPSIS

```
read(text, tok)
```

## DESCRIPTION

When the CCN Cloud is chosen, Mochi shows ☁ … while PyonKernel reads. When it does not answer, Mochi shows 📱 and the page reads the story itself by the same rules, so that play goes on offline; the notes say so.

## PARAMETERS

text: the story.
tok: the play's token; a newer play (or ■) makes this one stop showing things.

## RETURN VALUE

A promise of the reading.

## SEE ALSO

readInCloud, readInPage, then

## SOURCE

src/pyon.html, line 642

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
