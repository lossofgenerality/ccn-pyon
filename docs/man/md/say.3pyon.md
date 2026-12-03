# say(3pyon)

## NAME

say — show a few words in a creature's speech bubble

## SYNOPSIS

```
say(c, text, pink = false)
```

## DESCRIPTION

Puts the text in the creature's bubble and shows it; an empty text hides the bubble. The pink bubble is used for feelings and songs (にゃ!, ♪, ❤) and for what a lamp reads.

## PARAMETERS

c: the creature, as made by actor().
text: what it says; "" hides the bubble.
pink: true for a pink bubble; false by default.

## RETURN VALUE

Nothing.

## SEE ALSO

rest, ACT

## SOURCE

src/pyon.html, line 371

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
