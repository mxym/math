#!/usr/bin/env python3
"""Exact determinant specialization tests in three independently evaluated rings."""
from functools import lru_cache
from itertools import combinations, permutations, product
from random import Random

P = (2, 3, 5, 7, 11, 13)
S = 3
zero = (0,) * S

@lru_cache(None)
def radical_square(mask):
    ans = 1
    for i, p in enumerate(P):
        if mask & (1 << i):
            ans *= p
    return ans

def clean_add(acc, k, v):
    z = acc.get(k, 0) + v
    if z:
        acc[k] = z
    elif k in acc:
        del acc[k]

def rmul(a, b):
    c = {}
    for i, x in a.items():
        for j, y in b.items():
            clean_add(c, i ^ j, x * y * radical_square(i & j))
    return c

alpha = [{1 << (2*j): 1, 1 << (2*j+1): 1} for j in range(S)]
@lru_cache(None)
def rp(gamma):
    val = {0: 1}
    for g, a in zip(gamma, alpha):
        for _ in range(g):
            val = rmul(val, a)
    return val

def rank_mod(rows, p):
    rows = [list(r) for r in rows]
    rank = 0
    for j in range(len(rows[0])):
        k = next((k for k in range(rank, len(rows)) if rows[k][j] % p), None)
        if k is None:
            continue
        rows[rank], rows[k] = rows[k], rows[rank]
        inv = pow(rows[rank][j], -1, p)
        for k in range(rank + 1, len(rows)):
            a = rows[k][j]*inv % p
            rows[k][j:] = [(x-a*y) % p for x,y in zip(rows[k][j:], rows[rank][j:])]
        rank += 1
        if rank == len(rows):
            break
    return rank

@lru_cache(None)
def perms(n):
    return tuple((p, (-1)**sum(p[i] > p[j] for i in range(n)
                              for j in range(i+1,n)))
                 for p in permutations(range(n)))

def dpoly(matrix):
    out = {}
    for p, sign in perms(len(matrix)):
        deg = [0]*S
        for i,j in enumerate(p):
            x = matrix[i][j]
            if x == 0:
                break
            sign *= 1 if x > 0 else -1
            if abs(x) > 1:
                deg[abs(x)-2] += 1
        else:
            clean_add(out, tuple(deg), sign)
    return out

def drad(matrix):
    out = {}
    for p,sign in perms(len(matrix)):
        val = {0:sign}
        for i,j in enumerate(p):
            x=matrix[i][j]
            if x == 0:
                break
            v = {0:1} if abs(x)==1 else alpha[abs(x)-2]
            if x < 0:
                v = {a:-b for a,b in v.items()}
            val = rmul(val,v)
        else:
            for k,v in val.items():
                clean_add(out,k,v)
    return out

def dnum(matrix):
    det = 0
    for p,sgn in perms(len(matrix)):
        prod = sgn
        for i,j in enumerate(p):
            prod *= matrix[i][j]
            if not prod:
                break
        det += prod
    return det

def fiber(t, pairs_by_color, extra):
    rows = []
    for c, edges in enumerate(pairs_by_color):
        for u,v in edges:
            rows.append((c,[1 if j==2*u else (c+2) if j==2*u+1
                              else -1 if j==2*v else -(c+2) if j==2*v+1
                              else 0 for j in range(2*t)]))
    for u,v,h in extra:
        rows.append((None,[1 if j==2*u+h else -1 if j==2*v+h else 0
                           for j in range(2*t)]))
    return rows

def checks():
    basis = [rp(x) for x in product(range(4), repeat=S)]
    assert rank_mod([[a.get(i,0) for i in range(64)] for a in basis],65537) == 64
    rng=Random(540591)
    panels=total=nonzeros=zeros=0
    for t in (2,3,4):
        for _ in range(50):
            groups = []
            for c in range(S):
                labels=[rng.randrange(t) for _ in range(t)]
                groups.append([(next(i for i in range(j) if labels[i]==labels[j]),j)
                               for j in range(t) if labels[j] in labels[:j]])
            pairs=list(combinations(range(t),2))
            added=[(*rng.choice(pairs), rng.randrange(2)) for _ in range(3)]
            rows=fiber(t,groups,added)
            N=2*t
            B=2**(1+N*(N+1).bit_length())
            den=[pow(B,t**i) for i in range(S)]
            panels+=1
            for j in range(24):
                size=1+(j % min(5,len(rows),2*t))
                ix=rng.sample(range(len(rows)),size)
                cols=rng.sample(range(2*t),size)
                mat=[[rows[i][1][k] for k in cols] for i in ix]
                f=dpoly(mat)
                assert all(max(p)<t for p in f)
                got=drad(mat)
                manual={}
                for power,c in f.items():
                    for u, x in rp(power).items():
                        clean_add(manual, u, c*x)
                assert got == manual
                numeric=[]
                for i, row in zip(ix,mat):
                    c=rows[i][0]
                    numeric.append([(x if c is None else
                                     x*den[c] if abs(x)==1 else
                                     1 if x>0 else -1 if x<0 else 0)
                                    for x in row])
                v=dnum(numeric)
                assert bool(got)==bool(f)==bool(v)
                total+=1
                nonzeros+=bool(f)
                zeros+=not f
    print("Radical power-basis dimensions:", len(basis))
    print("Fiber panels / exact three-ring minors / nonzero / zero:",
          panels,total,nonzeros,zeros)
    assert nonzeros>250 and zeros>1000

if __name__ == "__main__":
    checks()
