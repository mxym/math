#!/usr/bin/env python3
"""Independent finite checks of SCC cosets and both hidden-marker reductions."""
from itertools import product
import random

def op(x,y,p=0):
    a,b,c=x
    d,e,f=y
    z=(a+d,b+e,c+f+a*e)
    return tuple(v%p for v in z) if p else z
def inv(x,p=0):
    a,b,c=x
    z=(-a,-b,-c+a*b)
    return tuple(v%p for v in z) if p else z
one=(0,0,0)

def reach(n,E,u,p):
    Q=[(u,one)]
    seen=set(Q)
    for x,g in Q:
        for a,b,h in E:
            if a==x:
                y=(b,op(g,h,p))
                if y not in seen:
                    Q.append(y)
                    seen.add(y)
    return [{g for x,g in Q if x==v} for v in range(n)]

def paths(n,E,u,p):
    Q=[(u,one)]
    seen={u:one}
    for x,g in Q:
        for a,b,h in E:
            if a==x and b not in seen:
                seen[b]=op(g,h,p)
                Q.append((b,seen[b]))
    return [seen[v] for v in range(n)]

rng=random.Random(64182)
cosets=points=roots=0
for p in (2,3,5):
    for n in (2,3,4):
        for _ in range(9):
            g=lambda:tuple(rng.randrange(p) for j in range(3))
            E=[(j,(j+1)%n,g()) for j in range(n)]
            E+=[(rng.randrange(n),rng.randrange(n),g()) for j in range(3)]
            actual=[reach(n,E,u,p) for u in range(n)]
            for root in range(n):
                A=paths(n,E,root,p)
                L=[op(op(A[u],g0,p),inv(A[v],p),p) for u,v,g0 in E]
                H=reach(1,[(0,0,h) for h in L],0,p)[0]
                assert H==actual[root][root]
                for u,v in product(range(n),repeat=2):
                    cos={op(op(inv(A[u],p),h,p),A[v],p) for h in H}
                    assert cos==actual[u][v]
                    cosets+=1
                    points+=len(cos)
                roots+=1

def interp(g,k):
    a,b,c=g
    return tuple((i,v) for i,v in [(1,a),(1,b),(2,c)] if i<k)
h_panels=k_trials=0
for _ in range(75):
    G=[tuple(rng.randrange(-2,3) for j in range(3)) for i in range(3)]
    R={one}
    for step in range(4):
        R |= {op(a,b) for a,b in product(R,G)}
    targets=sorted(R)[:5]+[(99,4,-7),(-80,0,2)]
    for v in targets:
        for K in (3,4,6):
            a=[(g,0) for g in R]+[(v,1)]
            def jet(item, precision):
                g, marker = item
                return interp(g,precision),marker if K<precision else 0
            vals=[jet(g,K) for g in a]
            assert (len(vals)>len(set(vals)))==(v in R)
            nxt={jet(g,K+1) for g in a}
            assert len(nxt)==len(a)
            h_panels+=1
        k_trials+=1

cases=assignments=markers=0
for n in range(1,5):
    for c in range(1,5):
        for i in range(12):
            clauses=[[(rng.randrange(n),rng.randrange(2)) for j in range(3)] for k in range(c)]
            U=[tuple(sum(int(bits[j]==a) for j,a in cl) for cl in clauses)
               for bits in product(range(2),repeat=n)]
            V=list(product((1,2,3),repeat=c))
            lowA={tuple(x%5 for x in u) for u in U}
            lowB={tuple(x%5 for x in v) for v in V}
            fullA={(u,0) for u in lowA}
            fullB={(v,1) for v in lowB}
            assert fullA.isdisjoint(fullB)
            observed=bool(lowA&lowB)
            assert observed==any(all(u) for u in U)
            assert len(fullA|fullB)-len(lowA|lowB)==len(lowA&lowB)
            cases+=1
            assignments+=len(U)
            markers+=len(lowA&lowB)
print("Live roots / exact endpoint cosets / covered values:",roots,cosets,points)
print("Heisenberg targets / hidden-marker precision panels:",k_trials,h_panels)
print("F5 clause panels / assignments / cross-branch marker collisions:",cases,assignments,markers)
