# main(3mangapdf)

## NAME

main — write manga.pdf

## SYNOPSIS

```
python3 tools/manga-pdf.py
```

## DESCRIPTION

Photographs every page, joins them into manga.pdf (640 × 960 points a page, the cover first), marks it to be read right to left with two pages side by side in the Japanese order (ViewerPreferences Direction R2L, PageLayout TwoPageRight), and gives it its title, its authors and the licence line. Run it after tools/build.py.

## EXAMPLE

```
python3 tools/build.py && python3 tools/manga-pdf.py
```

## SEE ALSO

serve, shoot

## SOURCE

tools/manga-pdf.py, line 49

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
