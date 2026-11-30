
"""Two-bank physical echo seam and affine cubic Gaussian-sum budget."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from random import Random
from statistics import median
from time import perf_counter
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings


def seam(n, M, d):
    t = n // 2
    after, before = M[(d-1) % len(M)], M[(d-2) % len(M)]
    u, v = sorted(set(next(g for g in after if t in g)) - {t})
    a, b = sorted(set(next(g for g in before if u in g)) - {u})
    c, e = sorted(set(next(g for g in before if v in g)) - {v})
    assert len({t, u, v, a, b, c, e}) == 7
    def S(z, h):
        return 4 * (z == 0) if h == 0 else 2 * (-1)**(z == 3)
    table = {}
    for s in range(16):
        shift = (1 << t) | sum((1 << w) for i, w in enumerate((a,b,c,e)) if s >> i & 1)
        for bu in (0, 1):
            for bv in (0, 1):
                weight = sum((-1)**(p*q+p*bu+q*bv)*S(s&3, p)*S(s>>2, q)
                             for p in (0, 1) for q in (0, 1))
                table[shift, bu, bv] = weight
    return u, v, table


def screen(n, d, M):
    u, v, table = seam(n, M, d)
    assert all(table.values()) and len(table) == 64 and sum(map(abs, table.values())) == 408
    assert n % 3 == 0 and d >= 4
    # Cubic terms at the last retained paired time cancel to degree <=2
    # for ANY fixed seam shift; every earlier time has disjoint cubes.
    blocks = 2 * (d - 3) * (n // 3)
    cap = 1 << (n - 2)
    leaves = 1 << blocks
    assert leaves > cap
    # Minimal absolute-triangle charge for leftovers on just one seam
    # atom. Its affine pieces each cover at most 1/leaves of the atom.
    exponent = n * (d - 3) - 7
    assert exponent >= 0
    leftover = F(min(map(abs, table.values())) << exponent) * (1 - F(cap, leaves))
    assert leftover > F(1, 20)
    z=leftover.numerator.bit_length()-leftover.denominator.bit_length()
    if F(1 << z) > leftover: z-=1
    assert F(1 << z) <= leftover < F(1 << (z+1))
    return dict(seam_controls=(u,v), atoms=len(table), weights=dict(sorted(Counter(table.values()).items())),
                cube_blocks=blocks, affine_leaves_at_least=leaves, cap=cap,
                elementary_omission_bound_floor_log2=z)


def prefix(n, M, banks, p):
    # Independent complete modular Fourier evolution, only for small tests.
    N=1<<n
    W=np.array([[(-1)**(x&y).bit_count() for y in range(N)] for x in range(N)], dtype=np.int64)
    diag=[]
    for G in M:
        masks=[sum(1<<a for a in g) for g in G]
        diag.append(np.array([(-1)**sum((x&m)==m for m in masks) for x in range(N)], dtype=np.int64))
    D=[]
    B=np.ones(N, dtype=np.int64)
    for j in range(banks):
        if j:B=(W@B)%p
        B=(diag[j%len(M)]*B)%p
        D.append(B.copy())
    return D


def seam_physical_controls():
    p=65521;n=9
    R=Random(701766)
    cols=[]
    for a,b in ((1,0),(0,1),(1,1)):
        G=[[] for _ in range(3)]
        for x in range(3):
            for y in range(3):G[(a*x+b*y)%3].append(3*x+y)
        cols.append(G)
    labels=np.arange(1<<n,dtype=np.int64)
    count=0
    for order in permutations(range(3)):
        for _ in range(5):
            relabel=R.sample(range(n),n)
            M=tuple(tuple(tuple(relabel[w] for w in g) for g in cols[j]) for j in order)
            d=R.randrange(3,10)
            u,v,K=seam(n,M,d)
            S=prefix(n,M,d,p); A,B=S[-3],S[-1]
            size=1<<n
            ref=int(B@B[labels^(1<<(n//2))])*pow(size,-d,p)%p
            passed=0
            for (shift,bu,bv),weight in K.items():
                X=labels[((labels>>u)&1)==bu]
                X=X[((X>>v)&1)==bv]
                passed+=weight*int(A[X]@A[X^shift])
            assert ref==passed*pow(2,-n*(d-2)-5,p)%p
            count+=1
    return count


def third(a,b,c):
    def det(x,y,z):
        return sum(((x>>i)&1)*((y>>j)&1)*((z>>k)&1)
                   for i,j,k in permutations((0,1,2)))&1
    return det(a,b,c)^det(a>>3,b>>3,c>>3)


def small_isotropic_controls():
    # Exhaust every 4-, 5-, and 6-space over F2^6 by row-reduced matrices.
    total,maximal=0,0
    for dim in (4,5,6):
        for pivot in combinations(range(6),dim):
            free=[(i,j) for i,p in enumerate(pivot) for j in range(p+1,6) if j not in pivot]
            for bits in range(1<<len(free)):
                rows=[1<<p for p in pivot]
                for h,(i,j) in enumerate(free):
                    rows[i]|=((bits>>h)&1)<<j
                total+=1
                if all(third(*q)==0 for q in combinations(rows,3)):
                    assert dim==4
                    for s in (0,3):
                        values={0}
                        for w in rows: values|={v^((w>>s)&7) for v in values}
                        assert len(values)==4
                    maximal+=1
    assert total==715 and maximal==49
    return total,maximal


def bench(n,d,reps=9):
    from verify_factor_alternating_fourier_frame import run as full
    T=[[],[],[]]
    for i in range(reps):
        for mode in ((i+j)%3 for j in range(3)):
            start=perf_counter()
            M=matchings(n)
            if mode!=0:screen(n,d,M)
            if mode!=1:
                _,bound,*_=full(n,M,d,True)
                assert bound<F(1,20)
            T[mode].append(1000*(perf_counter()-start))
    return tuple((round(median(s),3),round(min(s),3),round(max(s),3)) for s in T)


if __name__=="__main__":
    assert __debug__ and sys.argv[1:] in ([],["--test"],["--benchmark"])
    if sys.argv[1:]==["--test"]:
        print("Exact physical seam controls, binary subspace exhaustion:",
              seam_physical_controls(),small_isotropic_controls(),flush=True)
    for n,d in ((15,16),(18,10)):
        print(n,d,screen(n,d,matchings(n)),flush=True)
        if sys.argv[1:]==["--benchmark"]:
            print("Full / proof-only refusal / refusal + full, ms (median, min, max):",
                  bench(n,d),flush=True)
