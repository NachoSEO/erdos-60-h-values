"""h(n) lower bound from the census. A graph G with ex(n)+1 edges and c <= K four-cycles contains a C4-free spanning subgraph G'
with ex(n)+1-c' edges for c' <= c (delete one edge per 4-cycle). So min over G' in L(n, ex(n)+1-j) of the fewest 4-cycles
obtainable by adding j edges, for j = 1..K, gives min(h(n), K+1). Here j=1 uses L(n,ex) and j=2 uses L(n,ex-1).
#C4 counted directly as (1/2) * sum over vertex pairs of C(codegree, 2).
usage: check60.py n"""
import sys, itertools
sys.path.insert(0, '.')
from gen60 import g6_decode, EX, path as gpath
import os
def path(n, e):
    p = gpath(n, e)  # regenerated level in data/, else the shipped final list
    return p if os.path.exists(p) else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lists', f'final_L_{n}_{e}.g6')
n = int(sys.argv[1])
def c4(adj):
    t = 0
    for i in range(n):
        for j in range(i + 1, n):
            c = bin(adj[i] & adj[j]).count('1'); t += c * (c - 1) // 2
    return t // 2
best = {}
for j in (1, 2):
    lines = open(path(n, EX[n] + 1 - j)).read().split(); m = 10 ** 9; wit = None
    for line in lines:
        _, adj = g6_decode(line)
        assert c4(adj) == 0 and sum(bin(a).count('1') for a in adj) // 2 == EX[n] + 1 - j
        non = [(u, v) for u, v in itertools.combinations(range(n), 2) if not adj[u] >> v & 1]
        for F in itertools.combinations(non, j):
            a = adj[:]
            for u, v in F: a[u] |= 1 << v; a[v] |= 1 << u
            k = c4(a)
            if k < m: m, wit = k, (line, F)
    best[j] = (m, wit, len(lines)); print(f"n={n} j={j}: |L|={len(lines)} min C4 after adding {j} edge(s) = {m}  witness {wit}", flush=True)
print(f"=> h({n}) >= {min(3, best[1][0], best[2][0])} (capped at 3); best found graph has {min(best[1][0], best[2][0])} four-cycles")
