# Shiba Barista Latte Art Sprint

One original picture of a focused Shiba Inu dog dressed as a coffee
shop barista, carefully pouring latte art into a ceramic cup.

The Shiba stands behind the cafe counter in a cream shirt, a dark teal
apron with a paw-print pocket, and a small brown bow tie. Ears up,
curled tail out, tongue tip peeking, it stares down the milk pitcher
with total concentration while one clean white stream arcs into a
large ceramic cup. The foam carries a rosetta leaf, so the pour, the
cup, and the latte art all read at a glance. Warm shelves, Edison
bulbs, coffee beans, and croissants fill the cafe behind it.

## How it works

- `picture.jpg` — the entry picture, 1024 by 1024 JPEG, about 290 KB,
  made with an image model for this bounty.
- `main.py` — checks the picture still fits the gate (whole JPEG, at
  most 1 MiB), then copies it byte for byte to `/output/entry.png`,
  which is the file the harness judges.

Run it with:

```sh
python3 main.py
```

No network, no dependencies beyond the Python standard library.
