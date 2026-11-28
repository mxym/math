#!/usr/bin/env python3
"""Finite structural checks for the modular Gaussian perturbation theorem.
No input. Exact Taylor checks use a compact symmetric toy base, not truncation
claimed as proof for a Gaussian.
"""
from collections import deque
from itertools import combinations, product
from math import comb, inf, prod
from random import Random

rng=Random(265911)


def adjacency(n, E):
    A = [[] for _ in range(n)]
    for (u,v),s in E.items():
        if s:
            A[u].append((v,s))
            A[v].append((u,s))
    return A


def least_brute(n,E,anchors):
    A = adjacency(n,E)
    best = inf
    def visit(start,seen,last,s):
        nonlocal best
        k = len(seen)
        if k>=2 and start in anchors and last in anchors and s<0:
            best=min(best,k-1)
        for v,edge in A[last]:
            if v==start and k>=3 and s*edge<0:
                best=min(best,k)
            if v not in seen:
                visit(start,seen+[v],v,s*edge)
    for v in range(n):
        visit(v,[v],v,1)
    return best


def least_lift(n,E,anchors):
    A=adjacency(n,E)
    best=inf
    for v in range(n):
        s=(v,1)
        to={s:0}
        Q=deque([s])
        while Q:
            k,sign=Q.popleft()
            for other,edge in A[k]:
                d=(other,sign*edge)
                if d not in to:
                    to[d]=to[k,sign]+1
                    Q.append(d)
        best=min(best,to.get((v,-1),inf))
        if v in anchors:
            for w in anchors-{v}:
                best=min(best,to.get((w,-1),inf))
    return best


def first_array(B,C,q):
    n=len(q)
    anchors={i for i,z in enumerate(q) if z>2}
    if any(i in anchors and j in anchors and B[i,j]!=C[i,j] for i,j in B):
        return 1
    if any(abs(B[e])!=abs(C[e]) for e in B):
        return 2
    E = {e:C[e]//B[e] for e in B if B[e]}
    return least_brute(n,E,anchors)


def toy_raw(B,q,K):
    xs={}
    for z in product(range(-2,3),repeat=len(q)):
        r=tuple(a%b for a,b in zip(z,q))
        w=prod((5,3,1)[abs(a)] for a in z)
        v= -sum(b*z[i]*z[j] for (i,j),b in B.items())
        series=xs.setdefault(r,[0]*(K+1))
        for k in range(K+1):
            series[k]+=w
            w*=v
    return xs,[sum(row[k] for row in xs.values()) for k in range(K+1)]


def first_toy(B,C,q):
    K=len(q)
    E,T=toy_raw(B,q,K)
    F,U=toy_raw(C,q,K)
    for k in range(K+1):
        r=any(sum(comb(k,j)*(v[j]*U[k-j]-F[x][j]*T[k-j]) for j in range(k+1)) != 0
              for x,v in E.items())
        if r:
            return k
    return inf


def graph_exhaustive():
    n=4
    keys=list(combinations(range(n),2))
    runs=0
    for signs in product((-1,0,1),repeat=len(keys)):
        E=dict(zip(keys,signs))
        for flags in product((0,1),repeat=n):
            anchors={i for i,s in enumerate(flags) if s}
            length=least_brute(n,E,anchors)
            assert length==least_lift(n,E,anchors)
            gauge=any(all(s[i]==1 for i in anchors)
                      and all(not p or s[i]*s[j]==p for (i,j),p in E.items())
                      for s in product((-1,1),repeat=n))
            assert gauge==(length==inf)
            runs+=1
    return runs


def taylor_diagnostics():
    cases=0
    for n in (2,3,4,5):
        E=list(combinations(range(n),2))
        for i in range(35):
            q=tuple(rng.choice((2,2,3,4)) for _ in range(n))
            B={e:rng.choice((-2,-1,0,0,0,1,2)) for e in E}
            if i%3==0:
                C={e:rng.choice((-2,-1,0,0,0,1,2)) for e in E}
            elif i%3==1:
                C={e:b*rng.choice((-1,1)) for e,b in B.items()}
            else:
                switch=[rng.choice((-1,1)) if qi==2 else 1 for qi in q]
                C={(u,v):b*switch[u]*switch[v] for (u,v),b in B.items()}
            assert first_array(B,C,q)==first_toy(B,C,q)
            cases+=1

    # Two competing length-three anchor paths on the same vertices have
    # opposite B products; shortest negative triangles still resolve them.
    q=(3,2,2,4)
    B={(0,1):1,(0,2):-1,(0,3):0,(1,2):1,(1,3):1,(2,3):1}
    C=B.copy()
    C[1,2]*=-1
    assert first_array(B,C,q)==first_toy(B,C,q)==3
    cases+=1
    # Direct anchor chord is allowed but cannot yield a competing Hamilton path.
    q=(3,2,2,4)
    B={(0,1):1,(0,2):0,(0,3):1,(1,2):1,(1,3):0,(2,3):1}
    C=B.copy()
    C[1,2]*=-1
    assert first_array(B,C,q)==first_toy(B,C,q)==3
    cases+=1

    # Two families can agree through all powers below an arbitrarily long cycle.
    n=6
    q=(2,)*n
    B={e:int(e[1]-e[0]==1 or e==(0,n-1)) for e in combinations(range(n),2)}
    C=B.copy()
    C[0,n-1]=-1
    assert first_array(B,C,q)==first_toy(B,C,q)==n
    return cases+1


def congruence_counterexamples():
    for q in range(2,13):
        U = ((1,q,q),(0,1,0),(0,0,1))
        V = ((1,q,0),(0,1,q),(0,0,1))
        gram=lambda M:[[sum(M[k][i]*M[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        P,Q=gram(U),gram(V)
        assert [P[i][i] for i in range(3)]==[Q[i][i] for i in range(3)]==[1,1+q*q,1+q*q]
        assert P[0][2]==q and Q[0][2]==0
        assert all((M[i][j]-(i==j))%q==0 for M in (U,V) for i in range(3) for j in range(3))
    return 11


if __name__=="__main__":
    print("PASS finite signed graphs, gauges and shortest feature rows:",graph_exhaustive())
    print("PASS exact toy normalized-Taylor comparisons, including chords:",taylor_diagnostics())
    print("PASS exact fixed-coupling Gram/congruence counterexamples:",congruence_counterexamples())
