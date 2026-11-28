#!/usr/bin/env python3
"""Independent exact indexed-subset tests of the classical digit reduction."""
from itertools import product
from collections import Counter
from random import Random

def number(n,C):
    p=[10**k for k in range(n+len(C))]
    ws=[]
    for i,b in product(range(n),range(2)):
        ws.append(p[i]+sum(sum(v==i and l==b for v,l in c)*p[n+j]
                           for j,c in enumerate(C)))
    for j in range(len(C)):ws.extend([p[n+j],2*p[n+j]])
    t=sum(p[:n])+4*sum(p[n:])
    return ws,t

def witness(n,C,x):
    chosen=[2*i+v for i,v in enumerate(x)]
    for i,c in enumerate(C):
        slack=4-sum(x[v]==b for v,b in c)
        if slack<1 or slack>3:return None
        if slack&1:chosen.append(2*n+2*i)
        if slack&2:chosen.append(2*n+2*i+1)
    return tuple(chosen)

def solve(n,C):
    w,t=number(n,C)
    dp=Counter({0:1})
    for v in w:dp.update({s+v:c for s,c in dp.items()})
    actual=[witness(n,C,x) for x in product(range(2),repeat=n)
            if all(any(x[v]==b for v,b in c) for c in C)]
    assert all(y is not None and sum(w[i] for i in y)==t for y in actual)
    assert len(actual)==len(set(actual))==dp[t]
    return len(actual)

def main():
    rng=Random(44533);runs=0;sol=0
    special=[(2,[[(0,0)],[(0,1)]]),(3,[[(0,0),(0,0),(0,0)]]),
             (2,[[(0,0),(0,1),(1,0)]]),(3,[[]])]
    for n,C in special:runs+=1;sol+=solve(n,C)
    for i in range(48):
        n=2+i%4;C=[]
        for j in range(1+i%4):
            C.append([(rng.randrange(n),rng.randrange(2))
                       for k in range(1+rng.randrange(3))])
        runs+=1;sol+=solve(n,C)
    print(runs,"no-carry Boolean panels,",sol,"matching assignments, indexed slack bijection PASS")
if __name__=="__main__":main()
