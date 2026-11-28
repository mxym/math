#!/usr/bin/env python3
"""Explicit geometric comparison for state pruning and additive join algebras."""
from collections import Counter,defaultdict
from random import Random
from itertools import product

def gf4_mul(a,b):
    w=0
    for i in range(2):
        if b>>i&1:w^=a<<i
    if w&4:w^=7
    return w
def square(a):return gf4_mul(a,a)
def multiply_vec(a,b):return tuple(gf4_mul(x,y) for x,y in zip(a,b))
def closure(col):
    B={};q=[]
    def add(v):
        raw=sum(x<<(2*i) for i,x in enumerate(v))
        while raw:
            p=raw.bit_length()-1
            if p not in B:B[p]=raw;q.append(v);break
            raw^=B[p]
    add(col[0])
    for v in q:
        for g in col[1:]:add(multiply_vec(v,g))
    return len(B)
def roots(xs):
    p=[1]
    for x in xs:
        r=[0]*(len(p)+1)
        for i,y in enumerate(p):r[i]^=gf4_mul(x,y);r[i+1]^=y
        p=r
    assert all(x<2 for x in p)  # invariant under Frobenius
    return p

def explicit(E):
    count=Counter()
    for c in product(*E):
        if c[0][0]!=0 or c[-1][1]!=0:continue
        if any(x[1]!=y[0] for x,y in zip(c,c[1:])):continue
        a=0
        for _,_,u in c:a^=u
        count[a]+=1
    return count

def compress(E,modulus):
    n=len(E);R=[set() for k in range(n+1)]
    L=[set() for k in range(n+1)];R[-1].add(0);L[0].add(0)
    for j in range(n-1,-1,-1):
        R[j]={a for a,b,z in E[j] if b in R[j+1]}
    for j in range(n):
        L[j+1]={b for a,b,z in E[j] if a in L[j]}
    live=[[(a,b,x) for a,b,x in edges if a in L[j] and b in R[j+1]]
          for j,edges in enumerate(E)]
    if not any(live):return Counter(),0,0,0
    assert all(live)
    flow={(0,0):1};rank_tests=0;peaks=[]
    for edges in live:
        joined=[(b,x^s,w) for a,b,x in edges
                for (pr,s),w in flow.items() if a==pr]
        assert joined
        phi=[tuple(1 for b,z,w in joined),tuple(b for b,z,w in joined),
             tuple(z for b,z,w in joined)]
        new=defaultdict(int)
        for b,z,w in joined:new[b,z]=(new[b,z]+w)%modulus
        assert closure(phi)==len(new)
        # All zero-mod-p states are kept: support is computed independently.
        assert all((b,square(z)) in new and new[b,z]==new[b,square(z)]
                   for b,z in new)
        rank_tests+=1
        peaks.extend(sum(t==b for t,z in new) for b in set(t for t,z in new))
        flow=new
    end=Counter({z:w for (b,z),w in flow.items()})
    assert set(b for b,z in flow)=={0}
    assert all(v>0 for v in end.values())
    assert max(peaks)<=len(end)
    polys=[]
    for m in sorted(set(end.values())):polys.append(roots(z for z in end if end[z]==m))
    return end,rank_tests,len(polys),sum(len(a)-len(b) for a,b in zip(E,live))

def main():
    rnd=Random(73451);ranks=groups=pruned=0;trials=0
    for n in [2,3,4,5]:
        for it in range(12):
            E=[]
            for _ in range(n):
                row=[]
                for a,b in product(range(2),repeat=2):
                    for orb in [(0,),(1,),(2,3)]:
                        if rnd.randrange(4):row.extend((a,b,x) for x in orb)
                E.append(row)
            brute=explicit(E)
            got,u,v,c=compress(E,2**(3*n+4))
            assert got==brute
            ranks+=u;groups+=v;pruned+=c;trials+=1
    gap=[[(0,0,0)]+[(0,1,x) for x in range(4)],
         [(0,0,0)]+[(1,1,x) for x in range(4)]]
    got,u,v,c=compress(gap,2**12)
    assert got==Counter({0:1}) and c==8
    ranks+=u;groups+=v;pruned+=c;trials+=1
    n=72
    E=[[(a,b,z) for a,b,z in product(range(2),range(2),range(4))]]*n
    got,u,v,c=compress(E,2**(3*n+5))
    assert got==Counter({z:2**(3*n-3) for z in range(4)})
    ranks+=u;groups+=v;pruned+=c
    print(trials,"split-geometry small checks,",ranks,"exact subalgebra ranks,",
          groups,"output count groups,",pruned,
          "infeasible local labels pruned; each long-case fibre = 2^"+str(3*n-3))
if __name__=="__main__":main()
