# speak(3pyon)

## NAME

speak — say a word aloud with the device's own voice

## SYNOPSIS

```
speak(text)
```

## DESCRIPTION

Uses the browser's speech synthesis, with a British English or a Japanese voice according to lang(), a little slower and higher than usual. Anything still being said is cut off first. Nothing is said when Sounds is off or the browser has no speech. Nothing leaves the device.

## PARAMETERS

text: what to say: a key's name, or a number while counting.

## RETURN VALUE

Nothing.

## SEE ALSO

lang, soundsOn, keyButton

## SOURCE

src/pyon.html, line 351

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
