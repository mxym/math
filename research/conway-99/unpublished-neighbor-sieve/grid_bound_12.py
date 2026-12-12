"""Every vertex is in at most twelve grids. Needs the clean K4 exclusion."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product

V = range(7)
K = tuple(combinations(V, 2))
PERMS = [tuple(1 << K.index(tuple(sorted((p[x],p[y])))) for x,y in K)
         for p in permutations(V)]

def graphs(d):
    seen = set()
    for I in combinations(range(21), d):
        if sum(1<<i for i in I) in seen:
            continue
        E = tuple(K[i] for i in I)
        deg = [sum(x in e for e in E) for x in V]
        if 1 in deg or sorted(deg,reverse=True)!=deg:
            continue
        if any(all(not set(e)<=set(T) for e in E) for T in combinations(V,4)):
            continue  # a clean K4
        for P in PERMS:
            seen.add(sum(P[i] for i in I))
        yield E

def rows(E):
    # RREF of unsigned incidence over the rationals.
    n = len(E)
    A = [[Fraction(int(x in e)) for e in E] for x in V]
    pivot = []
    for j in range(n):
        k = len(pivot)
        h = next((i for i in range(k,7) if A[i][j]), None)
        if h is None:
            continue
        pivot.append(j)
        A[k],A[h] = A[h],A[k]
        A[k] = [a/A[k][j] for a in A[k]]
        for i in V:
            if i!=k:
                A[i] = [a-A[i][j]*b for a,b in zip(A[i],A[k])]
    free = [j for j in range(n) if j not in pivot]
    for vals in product(range(-2,4),repeat=len(free)):
        z = [0]*n
        for j,v in zip(free,vals):
            z[j] = v
        for i,j in enumerate(pivot):
            z[j] = -sum(A[i][k]*z[k] for k in free)
        if all(x.denominator==1 and -2<=x<=3 for x in z):
            yield tuple(map(int,z))

def allowed(s,e,x,dirty):
    if s == e:
        return -2<=x<=0
    if set(s)&set(e):
        return 0<=x<=2 if dirty else x==0
    return -1<=x<=3

def matrices(E):
    d = len(E)
    allrows = tuple(rows(E))
    W = {}
    for s in K:
        source = [z for z in allrows if all(allowed(s,e,x,s in E) for e,x in zip(E,z))]
        group = defaultdict(set)
        for C in combinations_with_replacement(source,4):
            t = tuple(-sum(v) for v in zip(*C))
            if s in E:
                i = E.index(s)
                if t[i] not in (4,6,8):
                    continue
                if sorted(r[i] for r in C)==[-2,-2,0,0]:
                    continue  # (0,0,2,2) cannot be a simple degree list
            elif any(t):
                continue
            group[t].add(C)
        if not group:
            return
        W[s] = group

    def symmetric(H):
        j = len(H)
        if j == d:
            yield H
            return
        for t in W[E[j]]:
            if all(t[k]==u[j] for k,u in enumerate(H)):
                yield from symmetric(H+(t,))

    for H in symmetric(()):
        choices = [W[s][H[E.index(s)] if s in E else (0,)*d] for s in K]
        yield H,choices

print("dirty  graph-representatives  symmetric-tables  survivors")
for d in range(9):
    G = list(graphs(d))
    n = survivors = 0
    for E in G:
        for H,choices in matrices(E):
            n += 1
            upper = [sum(max(sum(z[i]**2 for z in C) for C in group)
                         for group in choices) for i in range(d)]
            i = next((j for j in range(d) if upper[j]<7*H[j][j]), None)
            if i is None:
                survivors += 1
            else:
                print(E,"column",E[i],"requires",7*H[i][i],"upper",upper[i])
    print(d,len(G),n,survivors)
    if survivors:
        raise SystemExit("candidate found")
