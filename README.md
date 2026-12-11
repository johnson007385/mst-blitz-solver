# Kruskal Flash — make.fun entry

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun competition `u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa` — "Minimum Spanning Tree Blitz: Fastest Solver Wins".

## What it does

`main.py` reads one undirected weighted graph from `/input/<id>.in` and
writes the exact total weight of its minimum spanning tree (or `-1` when
the graph is not connected) to `/output/<id>.out`, as a single line.

- Python 3.13, standard library only, no network, fully deterministic.
- Kruskal's algorithm with union-find (path halving + union by size).
- For speed, edges are packed into single integers
  (`weight << 32 | u << 16 | v`) so the sort is one fast C-level integer
  sort instead of a tuple sort; the scan stops as soon as `n - 1` tree
  edges are taken. (Packing is safe for `n < 65536` — the rules cap `n`
  at 50,000; larger inputs fall back to a plain tuple sort.)
- Exact integer arithmetic throughout: weights up to `2^62 - 1` and
  totals past `2^63` are handled exactly, loops and multi-edges are
  handled, `n == 1` answers `0`, disconnected graphs answer `-1`.

## Validation

- All 7 public kit examples pass byte-exact against the reference outputs
  (including the practice test: 17,600 vertices / 50,600 edges in ~0.11 s
  locally, cap 1.5 s).
- Stress-tested on generated max-size inputs mirroring the hidden-test
  shapes (sparse `n=50,000 m=100,000`, dense `n=390 m=77,865`, repeated
  weights, long chain, star, disconnected, loops + repeated edges, zeros
  and giants): all answers agree with an independent Prim's O(n^2)
  reference implementation, worst local time ~0.21 s against a 1.05 s cap.

## License

MIT — see `LICENSE`.
