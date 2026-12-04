# shoot(3mangapdf)

## NAME

shoot — photograph every page of the manga

## SYNOPSIS

```
await shoot(port=8794)
```

## DESCRIPTION

Opens manga.html afresh at each page (manga.html?page=n#pn, so that the page opens flat, not mid-turn), waits for its fonts and lettering, and photographs that page alone at 2.5 times its size: 1600 × 2400 pixels for the 640 × 960 page.

## RETURN VALUE

The pages, in order from the cover, as Pillow images.

## SEE ALSO

main

## SOURCE

tools/manga-pdf.py, line 30

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
