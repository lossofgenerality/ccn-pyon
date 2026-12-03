# VOICE(3pyon)

## NAME

VOICE — the creatures' little voices

## SYNOPSIS

```
VOICE.nya(p)  VOICE.squeak(p)  VOICE.boing(p)  VOICE.pop(p)  VOICE.yawn(p)  VOICE.purr(p)  VOICE.tune(p)  VOICE.cheer(p)
```

## DESCRIPTION

Eight sounds made from tone(), as in ccn-voices' creatures.js: nya, a rising and falling triangle; squeak, two quick high chirps; boing, the sound of a jump; pop, a short square-wave pop (a bump or a dizzy landing); yawn, a long falling sigh (a nap, or a lamp that reads 0); purr, six low buzzes (a heart); tune, three notes of a major chord (singing, or a lamp that reads 1); cheer, two rising calls (the end of a story).

## PARAMETERS

p: the pitch factor of the creature that makes the sound (its actor record's pitch).

## RETURN VALUE

Nothing.

## INNER HELPERS

Defined inside it, and documented here: nya, squeak, boing, pop, yawn, purr, tune.

## SEE ALSO

tone, ACT, cheer

## SOURCE

src/pyon.html, line 340

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
