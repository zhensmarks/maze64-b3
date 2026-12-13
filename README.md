# maze64-b3

Shortest-path solver for batches of grid mazes, written in Python 3.13 with the
standard library only.

`main.py` reads the batch from `/input/<id>.in`, solves every maze and writes one
answer per line to `/output/<id>.out`.

Each maze is turned into a padded bitboard held in one Python integer: every open
cell is a bit, rows are laid out on a `cols + 2` stride so the padding bits absorb
the column shifts and no bounds check is ever needed. The search is a bidirectional
breadth-first sweep: a frontier is expanded with four shifts (`<< 1`, `>> 1`,
`<< stride`, `>> stride`) and one mask, and the two sides meet when an expansion
touches the other side's visited set, at which point `depth_a + depth_b` is the
shortest distance. Adding a whole frontier layer costs a handful of big-integer
operations rather than one Python iteration per cell, which is what keeps a
250,000-cell batch inside a few milliseconds.

MIT licensed.
