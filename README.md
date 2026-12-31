# Erdős #60: exact values h(20) = h(21) = h(23) = 3

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25824097.svg)](https://doi.org/10.5281/zenodo.25824097)

Let ex(n; C₄) be the largest number of edges in an n-vertex graph with no 4-cycle, and let

> h(n) = least number of 4-cycles (as subgraphs, not necessarily induced) in a graph on n vertices with ex(n; C₄) + 1 edges.

The published table (backlands420, erdosproblemaday submission 42bexr, VERIFIED 2026-12-23) left **2 ≤ h(n) ≤ 3** at n = 20, 21, 23, 28, 29, 34, 35. Its lower bounds come from the Afzaly–McKay census of *extremal* C₄-free graphs, and the reviewer did not try to close the ranges.

**Result.** h(20) = h(21) = h(23) = 3. This is computer-assisted and exhaustive, and it closes three of the seven ranges 2 ≤ h(n) ≤ 3 left by that table.

## Reduction

Suppose G has ex(n)+1 edges and c ≤ 2 four-cycles. Deleting one edge from each 4-cycle (one edge if they share one) leaves a C₄-free spanning subgraph G′ with ex(n) or ex(n)−1 edges. Deleting edges never creates a 4-cycle, and every 4-cycle of G lost an edge.

So G is obtained from some G′ ∈ L(n, ex) by adding 1 edge, or from some G′ ∈ L(n, ex−1) by adding 2 edges. Here L(n, e) is the set of C₄-free graphs with n vertices and exactly e edges, up to isomorphism. If every such augmentation has ≥ 3 four-cycles, then h(n) ≥ 3. A graph with exactly 3 four-cycles then gives h(n) = 3.

## Enumeration of L(n, e) (`gen60.py`)

Let G ∈ L(n, e) and let x be a vertex of minimum degree d. Then G − x ∈ L(n−1, e−d). Conversely, G is G − x plus a new vertex joined to a set S with:

- |S| = d;
- no two vertices of S have a common neighbour in G − x (otherwise there is a 4-cycle through x);
- every old vertex has new degree ≥ d (x has minimum degree).

Bounds on d: e − d ≤ ex(n−1) and d ≤ ⌊2e/n⌋. The generator applies every admissible extension to every graph of every needed level L(n−1, e−d) and keeps one graph per isomorphism class, using nauty's `labelg`. Levels with n ≤ 10 are produced directly by `geng -f` (squarefree graphs). The required levels are found top-down.

The ex(n) values are those of the Afzaly–McKay table (classical for n ≤ 21: Clapham–Flockhart–Sheehan, Yuansheng–Rowlinson).

### Controls

- **Extremal graphs.** |L(n, ex(n))| for n = 11…23 is 11, 3, 2, 1, 2, 2, 1, 1, 5, 1, 1, 13, 1, exactly the counts in the Afzaly–McKay census.
- **One edge below the maximum.** |L(n, ex−1)| for n = 13, 14, 15 is 39, 24, 22. Plain `geng -fu n e:e` gives the same counts.
- **Final level sizes.** |L(20, 46)| = 1, |L(20, 45)| = 16, |L(21, 50)| = 1, |L(21, 49)| = 4, |L(23, 56)| = 1, |L(23, 55)| = 85.
- **The ex values themselves.** `verify_ex.py` checks ex(n) for n ≤ 23 by induction, using the same extension rule: no C₄-free graph has ex(n)+1 edges. Base n ≤ 10 is by `geng -f`. For many n the step is pure counting: a minimum-degree vertex has degree d ≤ ⌊2e/n⌋, and e − ⌊2e/n⌋ > ex(n−1) leaves no admissible d. All values 4 ≤ n ≤ 23 are confirmed.

## Final check (`check60.py`)

For every G′ in L(n, ex) and every non-edge, and for every G′ in L(n, ex−1) and every pair of non-edges, the script counts 4-cycles directly as ½ Σ_{pairs} C(codeg, 2). It also asserts that each listed graph is C₄-free and has the stated number of edges.

| n | ex(n) | \|L(n,ex)\| | \|L(n,ex−1)\| | min #C₄ after +1 edge | min #C₄ after +2 edges | h(n) |
|---|---|---|---|---|---|---|
| 20 | 46 | 1 | 16 | 3 | 3 | **3** |
| 21 | 50 | 1 | 4 | 3 | 3 | **3** |
| 23 | 56 | 1 | 85 | 3 | 3 | **3** |

Witnesses with exactly 3 four-cycles are printed by `check60.py` (graph6 string and added edges) and stored in `witnesses.txt`. Each witness was also recounted by brute force over all 4-sets.

## Reproduce

Requires Python 3 and nauty (`geng`, `labelg` on PATH).

```
python3 gen60.py 20 46 && python3 gen60.py 20 45 && python3 check60.py 20   # about 1 minute
python3 gen60.py 21 50 && python3 gen60.py 21 49 && python3 check60.py 21
python3 gen60.py 23 56 && python3 gen60.py 23 55 && python3 check60.py 23   # the largest intermediate level is L(18,35) with 8,191,931 graphs; about an hour on 9 cores
python3 verify_ex.py 23
```

The final lists are included in `lists/` (graph6, one graph per line). `SHA256SUMS` lists their hashes. Intermediate levels are regenerated into `data/`.

## Small n: h(4..19) with the same code

`small_n/check60_n4_19.log` runs the same `gen60.py` and `check60.py` for every 4 ≤ n ≤ 19 (about 1.5 CPU-minutes). Each line gives |L(n, ex − j + 1)| and the least 4-cycle count after adding j edges, with a witness, so each value below is exact:

| n | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| h(n) | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

These small values are not new (see Qiao–Zhan, arXiv:2001.11723, and the erdosproblemaday.com working report on #60); they are included so that one repository covers h(n) for 4 ≤ n ≤ 23. They were not part of the reviewed submission nww4cf.

## Trust boundary

- The values ex(n; C₄) for n ≤ 23 come from the literature and the Afzaly–McKay table. `verify_ex.py` rechecks them by induction with this code, so in the end they rest on the same generator.
- Correctness of nauty (`geng`, `labelg`).
- No Lean formalisation.

## How to cite

Nacho Mascort, *Erdős Problem #60: exact values h(20) = h(21) = h(23) = 3*, Zenodo, 2026. https://doi.org/10.5281/zenodo.25824097 (all versions; v1.0 is https://doi.org/10.5281/zenodo.25824098).

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) chose the approach, wrote the code, ran the computations and wrote this text. A separate Claude subagent reviewed the argument and reran independent checks without being given the conclusions. Its findings for n = 20 and 21:
- **Its own generator.** It wrote a second generator, with its own codec, plain enumeration of d-subsets, direct C₄ and minimum-degree checks, and dedupe with Traces. Starting from geng's n = 14 lists, it reproduced every needed level as exactly the same set.
- **Comparison with geng.** Its sets are identical to `geng -f` at n = 10…15 for every e, and at n = 16 for e = 30 and e = 33.
- **McKay's files.** They match the generated L(n, ex) as sets for n = 10…23.
- **Consistency between levels.** Edge deletions and additions, and vertex deletions, land in the right neighbouring levels.
- **Final count.** It recounted with tr(A⁴): the minimum after adding edges is 3 in every case. As a control, n = 22 gives 1, the known value h(22) = 1.

Its minor remarks: cached levels are reused without checks, and files are written non-atomically. All the lists the claim needs were regenerated and compared. The n = 23 lists come from the same pipeline; L(23, 56) matches McKay's file.
