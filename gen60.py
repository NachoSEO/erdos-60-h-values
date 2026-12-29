"""Exhaustive generation of C4-free graphs L(n,e) (n vertices, exactly e edges, no 4-cycle as a subgraph), up to isomorphism.
Every G in L(n,e) with a minimum-degree vertex x of degree d arises from G-x in L(n-1,e-d) by adding x adjacent to a set S with
 (i) |S| = d, (ii) no two vertices of S have a common neighbour (otherwise a C4 through x), (iii) d <= new degree of every old vertex.
Base: n <= BASE generated directly by geng -f (squarefree). Isomorphism classes via nauty labelg.
Needed levels are computed top-down from the target using e-d <= ex(n-1) and d <= floor(2e/n).
usage: gen60.py n e [workers]"""
import sys, subprocess, os, itertools
from functools import lru_cache
from multiprocessing import Pool
EX = {1:0,2:1,3:3,4:4,5:6,6:7,7:9,8:11,9:13,10:16,11:18,12:21,13:24,14:27,15:30,16:33,17:36,18:39,19:42,20:46,21:50,22:52,23:56,24:59,25:63,26:67,27:71,28:76,29:80,30:85,31:90,32:92,33:96,34:102,35:106}
BASE = 10
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')

def g6_decode(s):
    s = s.strip(); data = [ord(c) - 63 for c in s]; n = data[0]; bits = []
    for x in data[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    adj = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: adj[i] |= 1 << j; adj[j] |= 1 << i
            k += 1
    return n, adj
def g6_encode(n, adj):
    bits = [(adj[i] >> j) & 1 for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    return chr(n + 63) + ''.join(chr(63 + int(''.join(map(str, bits[i:i + 6])), 2)) for i in range(0, len(bits), 6))
def canon(lines):
    if not lines: return []
    r = subprocess.run(['labelg', '-q'], input='\n'.join(lines) + '\n', capture_output=True, text=True, check=True)
    return sorted(set(r.stdout.split()))

def extend(args):
    line, d = args
    n, adj = g6_decode(line); deg = [bin(a).count('1') for a in adj]
    if any(x < d - 1 for x in deg): return []
    must = [v for v in range(n) if deg[v] == d - 1]
    if len(must) > d: return []
    # compatible: no common neighbour
    ok = [[(adj[u] & adj[v]) == 0 for v in range(n)] for u in range(n)]
    if any(not ok[u][v] for u, v in itertools.combinations(must, 2)): return []
    cand = [v for v in range(n) if v not in must and all(ok[v][u] for u in must)]
    out = []
    def rec(start, chosen):
        if len(chosen) == d:
            a = adj[:] + [0]
            for v in chosen: a[v] |= 1 << n; a[n] |= 1 << v
            out.append(g6_encode(n + 1, a)); return
        for i in range(start, len(cand)):
            v = cand[i]
            if all(ok[v][u] for u in chosen): rec(i + 1, chosen + [v])
    rec(0, list(must))
    return out

def path(n, e): return f"{D}/L_{n}_{e}.g6"
def level(n, e, pool):
    if e < 0 or e > EX[n]: return []
    p = path(n, e)
    if os.path.exists(p): return open(p).read().split()
    if n <= BASE:
        r = subprocess.run(['geng', '-fq', str(n), f'{e}:{e}'], capture_output=True, text=True, check=True)
        res = canon(r.stdout.split())
    else:
        res = set()
        for d in range(max(0, e - EX[n - 1]), (2 * e) // n + 1):
            par = level(n - 1, e - d, pool)
            chunk = []
            for out in pool.imap_unordered(extend, [(l, d) for l in par], chunksize=64):
                chunk += out
                if len(chunk) > 200000: res |= set(canon(chunk)); chunk = []
            res |= set(canon(chunk))
        res = sorted(res)
    open(p, 'w').write(''.join(x + '\n' for x in res))
    print(f"L({n},{e}) = {len(res)}", flush=True)
    return res

if __name__ == '__main__':
    n, e = int(sys.argv[1]), int(sys.argv[2]); w = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    os.makedirs(D, exist_ok=True)
    with Pool(w) as pool: level(n, e, pool)
