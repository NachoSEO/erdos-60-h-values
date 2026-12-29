"""Self-check of the ex(n; C4) values used, by induction on n.
Base n <= 10: geng -f finds no C4-free graph with ex(n)+1 edges.
Step: if ex(n-1) is right, every C4-free graph with ex(n)+1 edges arises by the min-degree extension of gen60.py from
L(n-1, ex(n)+1-d) with d >= ex(n)+1-ex(n-1); we generate them and find none. Lower bound ex(n) is attained since L(n, ex(n)) is nonempty.
usage: verify_ex.py nmax"""
import sys, subprocess
from multiprocessing import Pool
import gen60
from gen60 import EX, level, extend, canon
def main():
    nmax = int(sys.argv[1])
    with Pool(8) as pool:
        for n in range(4, nmax + 1):
            e = EX[n] + 1
            if n <= gen60.BASE:
                r = subprocess.run(['geng', '-fq', str(n), f'{e}:{e}'], capture_output=True, text=True, check=True); found = r.stdout.split()
            else:
                found = []
                for d in range(max(0, e - EX[n - 1]), (2 * e) // n + 1):
                    for out in pool.imap_unordered(extend, [(l, d) for l in level(n - 1, e - d, pool)], chunksize=64): found += out
            assert not found, (n, len(found))
            assert level(n, EX[n], pool), n
            print(f"ex({n}) = {EX[n]} confirmed", flush=True)


if __name__ == '__main__':
    main()
