#!/usr/bin/env python3
"""Exact finite fixtures for affine walk observations, independent of log solver."""
from collections import defaultdict
from itertools import product

def eye(d):
    return tuple(tuple(int(i == j) for j in range(d)) for i in range(d))

def matmul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b))
                 for row in a)

def raw(g,h):
    A,b=g
    B,c=h
    return matmul(A,B),tuple(x+sum(a*v for a,v in zip(row,c))
                              for x,row in zip(b,A))

def step(states,edges):
    out=set()
    for u,A,b in states:
        for i,v,C,c in edges:
            if u==i:
                D,d=raw((C,c),(A,b))
                out.add((v,D,d))
    return out

def fibres(states):
    ans=defaultdict(set)
    for v,A,b in states:
        ans[v,A].add(b)
    return ans

def shear():
    I=eye(2)
    A=((1,1),(0,1))
    counts=[]
    distortion=[]
    for d in (False,True):
        E=[(0,0,A,(0,0)),(0,0,I,(0,1))]
        if d:
            E.append((0,0,I,(0,0)))
        S={(0,I,(0,0))}
        gained=set()
        checked=0
        for n in range(1,11):
            S=step(S,E)
            current=fibres(S)
            if not d:
                assert len(current)==n+1
                assert len(S)==n+1+n*(n*n-1)//6
                assert max(map(len,current.values()))==n*n//4+1
                distortion.append(max(map(len,current.values())))
            for (v,M),f in current.items():
                if not d:
                    assert {b[1] for b in f} == {n-M[0][1]}
                for a,b in product(f,repeat=2):
                    gained.add(tuple(x-y for x,y in zip(a,b)))
                checked+=1
        assert (1,0) in gained
        assert ((0,1) in gained)==d
        counts.append(checked)
    E=[(0,0,A,(a,b)) for a,b in product((0,1),repeat=2)]
    S={(0,I,(0,0))}
    seq=[]
    for n in range(1,17):
        S=step(S,E)
        total=(n+1)**2+n*(n+1)*(n-1)//6
        assert len(S)==total and len(fibres(S))==1
        seq.append(len(S))
    return counts,distortion,seq

def different_gauges():
    # At the non-base vertex, the collision is rotated from e1 to e2.
    I=eye(2)
    A=((1,1),(0,1))
    P=((0,-1),(1,0))
    Q=((0,1),(-1,0))
    E=[(0,0,A,(0,0)),(0,0,I,(0,1)),(0,1,P,(5,7)),(1,0,Q,(-7,7))]
    output=[]
    for start in range(2):
        S={(start,I,(0,0))}
        seen=set()
        checks=0
        for n in range(1,9):
            S=step(S,E)
            for (u,M),f in fibres(S).items():
                fixed={b[1-u] for b in f}
                assert len(fixed)==1
                varying={b[u] for b in f}
                if len(varying)>1:
                    seen.add(u)
                checks+=1
        assert seen=={0,1}
        output.append(checks)
    return output

def beyond_radius():
    I=eye(3)
    A=((1,1,0),(0,1,0),(0,0,1))
    B=((1,0,0),(1,1,0),(0,0,1))
    invB=((1,0,0),(-1,1,0),(0,0,1))
    E=[(0,0,A,(0,0,1)),(0,0,B,(0,0,0))]
    S={(0,I,(0,0,0))}
    for n in range(1,12):
        S=step(S,E)
        assert len(fibres(S))==len(S)==2**n
    term=raw((A,(0,0,1)),(invB,(0,0,0)))
    out=I,(0,0,0)
    for j in range(6):
        out=raw(term,out)
        if j<5:
            assert out[0]!=I
    assert out==(I,(0,0,6))
    return len(S),out[1]

if __name__=="__main__":
    print("shear exact horizons, central distortion, and degree-three fibre:",*shear())
    print("two-vertex fixed-endpoint observations:",different_gauges())
    print("positive free observations and signed kernel boundary:",*beyond_radius())
