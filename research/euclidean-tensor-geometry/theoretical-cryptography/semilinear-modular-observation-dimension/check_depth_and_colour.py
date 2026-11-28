#!/usr/bin/env python3
"""Independent small critical-exponent and depth-tradeoff checks."""
from itertools import combinations, product
from math import gcd

def edges4():
    possible = list(combinations(range(4),2))
    return ([e for i,e in enumerate(possible) if mask>>i&1] for mask in range(64))

def chromatic(n,edges):
    # Colouring by partitions into independent sets, not by linear forms.
    adj = [{b if a == i else a for a,b in edges if i in (a,b)} for i in range(n)]
    def can(colours,j,blocks):
        if j == n:
            return True
        for block in blocks:
            if not (block & adj[j]):
                block.add(j)
                if can(colours,j+1,blocks):
                    return True
                block.remove(j)
        return len(blocks) < colours and can(colours,j+1,blocks+[{j}])
    return next(c for c in range(1,n+1) if can(c,0,[]))

def rank_exponent(p,n,edges):
    # Each row covers exactly the edge-feature vectors with nonzero pairing.
    masks = []
    for w in product(range(p),repeat=n):
        masks.append(sum((w[i]!=w[j])<<ind for ind,(i,j) in enumerate(edges)))
    allmask = (1<<len(edges))-1
    depth = {0}
    for k in range(n+1):
        if allmask in depth:
            return k
        depth = {a|b for a in depth for b in set(masks)}
    assert False

def independent_columns(columns,p,E):
    """Exact membership when L_i=p e_i + span later axes."""
    m = p**E
    k = len(columns[0])
    sub = {(0,)*k}
    for col in reversed(columns):
        pcol = tuple(p*c % m for c in col)
        subgroup = {tuple((a+t*b)%m for a,b in zip(s,pcol))
                    for s in sub for t in range(m)}
        if col in subgroup:
            return False
        sub = {tuple((a+t*b)%m for a,b in zip(s,col))
               for s in sub for t in range(m)}
    return True

def main():
    graphs = cyclic = diagonal = passes = 0
    for edges in edges4():
        c = chromatic(4,edges)
        for p in (2,3,5):
            k = next(k for k in range(5) if p**k>=c)
            assert k == rank_exponent(p,4,edges)
            graphs += 1
    for p in (2,3):
        for E in (1,2,3):
            m = p**E
            for n in range(1,5):
                if m**n > 50000:
                    continue
                got = False
                # In a cyclic target, subgroup membership is also gcd testing.
                for ts in product(range(m),repeat=n):
                    d=m
                    good=True
                    for a in reversed(ts):
                        if a % gcd(d,p*a) == 0:
                            good=False
                            break
                        d=gcd(d,a)
                    if good:
                        got=True
                        break
                assert got == (E>=n)
                cyclic+=1
    for p in (2,3):
        for E in (1,2):
            for k in (1,2):
                nmax=min(k*E+1,4)
                for n in range(1,nmax+1):
                    m=p**E
                    alph=tuple(product(range(m),repeat=k))
                    if len(alph)**n > 100000:
                        continue
                    got=any(independent_columns(cs,p,E)
                            for cs in product(alph,repeat=n))
                    assert got == (k*E>=n)
                    diagonal+=1
                for n in range(1,k*E+1):
                    w=[tuple(p**(i%E) if j==i//E else 0 for j in range(k))
                       for i in range(n)]
                    assert independent_columns(w,p,E)
                    passes+=1
    print("PASS graph-critical",graphs,"cyclic chains",cyclic,
          "exhaustive product targets",diagonal,"block witnesses",passes)

if __name__ == "__main__":
    main()
