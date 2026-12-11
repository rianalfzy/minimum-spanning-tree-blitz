# Minimum Spanning Tree Blitz

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rianalfzy/minimum-spanning-tree-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rianalfzy/minimum-spanning-tree-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun Minimum Spanning Tree Blitz bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

Exact MST solver in Python 3.13 (standard library only).

`main.py` reads the only file in `/input`, packs each edge into one
integer `(weight << 32) | (u << 16) | v`, sorts the packed edges, and
runs Kruskal with a single-array union-find (negative size at roots,
path halving, early exit once the tree is complete). It writes the MST
total weight, or `-1` when the graph is disconnected, to the matching
file in `/output`.
