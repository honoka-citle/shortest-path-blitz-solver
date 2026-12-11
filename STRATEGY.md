# Strategy — Shortest Path Blitz

## Shape of the problem

One directed graph per test (up to 25,000 nodes, 60,000 edges, 50,000
queries), non-negative integer weights up to 10^12, exact integer answers
(some past 2^53, so no floats anywhere). The binding bound is the
*reach*: summed over the distinct query sources, reachable nodes plus
their out-edges stay under 160,000. That makes the total search work
small and fixed; what separates entries is overhead — parsing, per-source
setup, and not searching past the last target anyone asked about.

## Design choices

- **Parse once, flat.** The whole file becomes one list of ints via
  `map(int, data.split())`, then edges and queries are read off by index.
  No per-line work, no string handling after the split.
- **Adjacency built once**, as a list of `(v, w)` tuples per node.
  Self-loops are dropped while building (with non-negative weights they
  can never shorten a path). Parallel edges are all kept — deduplicating
  them costs a hash or sort pass over every edge to save relaxations on
  the few tests that have parallels, and Dijkstra already takes the
  lightest relaxation naturally.
- **Queries grouped by source.** One Dijkstra per distinct source, never
  per query, so the 50,000-queries-over-25-pairs test costs six searches.
  `s == t` is answered 0 during grouping and never enters a target set,
  which also means a source asked only about itself costs no search.
- **Early stop.** Each search tracks the set of targets still unsettled
  for its source and breaks the moment the last one is popped from the
  heap. On tests where targets cluster near the source this skips most
  of the graph; where they don't, it costs one set lookup per settled
  node.
- **Stamp arrays instead of fresh distance lists.** `dist` and `seen`
  are allocated once at size N and reused for every source; `seen[v]`
  holds the generation (source number) that last wrote `dist[v]`. The
  many-sources tests (291–458 sources) would otherwise pay O(N) list
  initialisation per source — several million slot writes that dwarf the
  actual searching on small graphs.
- **No-edge fast path.** With M = 0 the answer is 0 exactly where
  `s == t` and -1 elsewhere, computed straight from the parsed ints
  without building adjacency. That test has the tightest cap (0.6 s,
  interpreter start included), so it should do the least possible work.
- **Exactness details.** Distances are Python ints end to end; the
  stale-entry check `d != dist[u]` (rather than a settled set) keeps
  zero-weight edges and zero cycles correct, since a node first reached
  expensively is still improved when a cheaper path appears.

## What was deliberately not done

- No Dial/bucket Dijkstra for the small-weight tie test: a second
  algorithm is a second place to be wrong, and heap Dijkstra over
  ~35k edges is already a few milliseconds.
- No bidirectional search: queries share sources, so one forward search
  per source with early stop dominates per-query bidirectional work.
- No parallel-edge dedup and no adjacency sorting: both cost more than
  the relaxations they save at these sizes.

## Verification

Correctness, all against independent implementations:

- The 4 public examples (ex1-brief, ex2-edges, ex3-single, p1-practice)
  reproduce the reference outputs exactly, run through the real file
  interface (case file in a scratch input dir, answers read back from a
  scratch output dir).
- 3,000 random small graphs (1–14 nodes, self-loops, parallel edges,
  weights including 0, 10^9 and 10^12) checked against Floyd–Warshall.
- 300 random medium graphs (50–600 nodes) checked against a plain
  reference Dijkstra with a fresh distance list per source.
- Hand cases: single node, no edges, zero-weight edge and zero cycle,
  parallel edges (lightest in the middle), self-loop with `s == t`,
  first-reached-expensively, repeated queries, one target from several
  sources, and a 3×10^12 chain beating a dearer direct edge.

Timings (local Python 3.12, best of 5, parse + solve; the grader's
Python 3.13 sandbox is slower, and the rules put its reference at
roughly 5–8× a fast laptop — every shape below stays inside its cap
even at 8×):

| shape | time |
| --- | --- |
| practice test (13,003 nodes, 27,207 edges, 10,000 queries) | 85 ms (115 ms incl. interpreter start) |
| sparse random 15k nodes / 30k edges / 15k queries / 2 sources | 62 ms |
| chain 20k nodes, weights 10^11–10^12, shortcuts, 10k queries | 67 ms |
| fan-out hub, 21k nodes / 52k edges / 10k queries | ~130–150 ms |
| repeated pairs, 50k queries over 25 pairs | ~110–120 ms |
| many ties, weights 0/1/2, 12k nodes / 35k edges | 93 ms |
| road grid 12,100 nodes / ~41k edges / 10k queries | 68 ms |
| many sources, 150 small graphs, 300 sources | ~42–49 ms |
| tiny-graph swarm, 244 graphs, ~488 queries | 12 ms |
| no edges, 603 queries | 0.3 ms (31 ms incl. interpreter start) |

The heavy shapes are dominated by parsing and adjacency building, not
searching — the reach bound keeps total Dijkstra work near 160,000
node/edge visits however the queries are arranged.
