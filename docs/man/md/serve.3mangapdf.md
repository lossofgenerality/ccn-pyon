# serve(3mangapdf)

## NAME

serve — serve the repository on localhost

## SYNOPSIS

```
serve(port=8794)
```

## DESCRIPTION

Starts a small web server over the repository's folder in a background thread, so that manga.html loads its pictures and scripts exactly as it does on the site.

## PARAMETERS

port: 8794 by default.

## RETURN VALUE

The server; shut it down when done.

## SEE ALSO

shoot, main

## SOURCE

tools/manga-pdf.py, line 21

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
