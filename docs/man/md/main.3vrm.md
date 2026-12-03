# main(3vrm)

## NAME

main — build mochi.vrm and onigiri.vrm

## SYNOPSIS

```
python3 tools/make-vrm.py [--thumbs DIR]
```

## DESCRIPTION

Writes art/vrm/mochi.vrm and art/vrm/onigiri.vrm, each with its thumbnail from DIR/mochi.png and DIR/onigiri.png when --thumbs is given (tools/vrm-figures.py draws them).

## EXAMPLE

```
python3 tools/vrm-figures.py --work /tmp/vrm-figures
python3 tools/make-vrm.py --thumbs /tmp/vrm-figures/thumbs
```

## SEE ALSO

build, main(3vrmfig)

## SOURCE

tools/make-vrm.py, line 615

## AUTHOR

Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.

## COPYRIGHT

© Computational Classnotes · CC BY-NC-SA 4.0
