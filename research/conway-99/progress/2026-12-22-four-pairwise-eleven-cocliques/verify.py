#!/usr/bin/env python3
"""Four pairwise-eleven 22-cocliques in srg(99,14,1,2): integer Farkas replay.
No external data, packages, network, or numerical solver.
"""
from itertools import combinations
from math import comb
# A ray is written on permutation-symmetrized counting rows, with the orientation
# of any edge-balance row taken from lower to higher mask cardinality.
rays={
7: {('n', 0): 18, ('n', 1): 18, ('n', 2): 18, ('n', 4): 18, ('x', 0, 1, 0): 45327, ('ed', 0, 2, 0): -90090, ('x', 0, 2, 0): 11824, ('x', 0, 4, 0): -3378, ('x', 1, 1, 0): 40541, ('x', 1, 2, 1): -362613, ('ed', 1, 2, 0): -94595},
6: {('n', 0): 16, ('n', 1): 16, ('n', 2): 16, ('n', 3): 16, ('n', 4): 16, ('ed', 0, 1, 0): -543061, ('x', 0, 1, 0): 5700, ('ed', 0, 2, 0): 395958, ('x', 0, 2, 0): 11400, ('ed', 0, 3, 0): 22800, ('x', 0, 3, 0): 16582, ('x', 0, 4, 0): -66517, ('x', 1, 2, 1): -99618, ('ed', 1, 2, 0): -704847, ('x', 1, 3, 1): 121429, ('x', 1, 4, 1): 298853, ('x', 2, 2, 2): 780408, ('x', 2, 2, 1): -199235, ('x', 2, 3, 2): -443648, ('x', 2, 3, 1): 22329, ('x', 3, 4, 3): -22329},
5: {('n', 0): 16, ('n', 1): 16, ('n', 2): 16, ('n', 3): 16, ('n', 4): 16, ('ed', 0, 1, 0): -210353, ('x', 0, 1, 0): 12390, ('ed', 0, 2, 0): -40799, ('x', 0, 2, 0): 24779, ('ed', 0, 3, 0): 586555, ('x', 0, 3, 0): -49992, ('x', 0, 4, 0): -26999, ('x', 1, 2, 1): -30359, ('ed', 1, 2, 0): 219113, ('x', 1, 3, 1): -37662, ('ed', 1, 3, 0): -1342493, ('x', 1, 4, 1): 91077, ('x', 2, 2, 1): -60718, ('x', 2, 3, 2): -246876, ('x', 2, 3, 1): 19139, ('x', 3, 3, 3): 2028688, ('x', 3, 4, 3): -19139},
4: {('n', 0): 16, ('n', 1): 16, ('n', 2): 16, ('n', 3): 16, ('n', 4): 16, ('ed', 0, 2, 0): 115385, ('x', 0, 2, 0): -12821, ('x', 1, 2, 1): -12821, ('ed', 1, 2, 0): 115385},
3: {('n', 0): 12, ('n', 1): 12, ('n', 3): 12, ('n', 4): 12, ('ed', 0, 1, 0): 225254, ('x', 0, 1, 0): -480785, ('ed', 0, 3, 0): -1159373, ('x', 0, 3, 0): 147344, ('x', 0, 4, 0): 620055, ('x', 1, 1, 1): 1272943, ('x', 1, 3, 1): 1089402, ('x', 1, 4, 1): 383565, ('x', 3, 4, 3): -614202},
}

def sym(row):
    kind,m,*rest=row
    if kind=='n': return ('n',m.bit_count()),1
    v=rest[0]; i,j=m.bit_count(),v.bit_count()
    key=(kind,min(i,j),max(i,j),(m&v).bit_count())
    if kind=='ed':return key,(i<j)-(i>j)
    return key,1

def profiles(m,N):
    # Enumerate degree distributions among all NONEMPTY, allowable mask classes.
    # Empty mask gets the leftover degree. Remaining membership demand comes
    # from 0/4 neighbor incidence with each of the four exact Hoffman sets.
    av=sorted((v for v in range(1,16) if N[v] and not v&m),key=int.bit_count,reverse=True)
    R=[0 if (m>>i)&1 else 4 for i in range(4)]
    p=[0]*16
    miss=[(1<<i)|(1<<j) for i,j in combinations(range(4),2) if not (m & ((1<<i)|(1<<j)))]
    def rec(k,left):
        if k==len(av):
            if any(R) or left>N[0]-(m==0):return
            if not all(2<=sum(p[v] for v in av if v&ij==ij)<=3 for ij in miss):return
            p[0]=left;yield tuple(p);p[0]=0;return
        v=av[k]; bits=[i for i in range(4) if (v>>i)&1]
        hi=min(left,N[v],*(R[i] for i in bits))
        for d in range(hi+1): # no singleton shortcut is needed
            p[v]=d
            for i in bits:R[i]-=d
            yield from rec(k+1,left-d)
            for i in bits:R[i]+=d
        p[v]=0
    yield from rec(0,14)

def verify(t):
    N=[(49+t,10-t,t-3,7-t,t)[v.bit_count()]for v in range(16)]
    masks=[m for m in range(16)if N[m]]
    def c(*args):
        k,sg=sym(args);return sg*rays[t].get(k,0)
    # All columns AND rhs below are twice the usual integer moment rows to
    # allow half the internal directed-edge contribution in the x(i,i) row.
    rhs=sum(2*c('n',m)*N[m]for m in masks)
    sel=list(combinations(masks,2))
    rhs+=sum(4*c('x',m,n)*N[m]*N[n]for m,n in sel)
    rhs+=sum(2*c('x',m,m)*N[m]*(N[m]-1)for m in masks)
    count=0;least=None
    for m in masks:
        for p in profiles(m,N):
            z=2*c('n',m)
            for i,j in sel:
                if m==i and not i&j:z+=2*c('ed',i,j)*p[j]
                if m==j and not i&j:z-=2*c('ed',i,j)*p[i]
                z+=2*c('x',i,j)*(p[i]*p[j]+(p[j] if m==i else 0))
            for i in masks:z+=c('x',i,i)*(p[i]*(p[i]-1)+(p[i] if m==i else 0))
            assert z>=0,(t,m,p,z)
            count+=1;least=z if least is None else min(least,z)
    assert count=={3:29,4:225,5:249,6:203,7:60}[t] and rhs<0
    print(f'fourfold {t}: {count} profiles; least ray-column {least}, exact RHS {rhs} <0')
for t in range(3,8):verify(t)
