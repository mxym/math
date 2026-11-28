"""Exact all-flow checks for uniform progression products on one ray."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement

def sparse(arcs):
    P={0:1}
    for a,b in arcs:
        Q=defaultdict(int)
        for x,c in P.items():
            for j in range(b//a):Q[x+j*a]+=c
        P=dict(Q)
    return P
def omega(m):
    r=0
    for p in range(2,m+1):
        while m%p==0:m//=p;r+=1
        if m==1:return r
def imbal(arcs):
    d=Counter()
    for a,b in arcs:d[a]-=1;d[b]+=1
    return {a:k for a,k in d.items() if k}

def check(arcs):
    P=sparse(arcs);n=len(P);d=imbal(arcs)
    A=tuple(a for a,k in d.items() for _ in range(max(0,-k)))
    B=tuple(a for a,k in d.items() for _ in range(max(0,k)))
    V=sorted({a*j for a in A for b in B if b%a==0 and 2<=b//a<=n
                     for j in range(1,b//a+1) if (b//a)%j==0})
    @lru_cache(None)
    def paths(a,b):
        if a==b:return ((),)
        return tuple(((a,q),)+p for q in V if a<q<=b and q%a==0 and q//a<=n
                                  for p in paths(q,b))
    out=set();transport_costs=[]
    def visit(i,available,acc,cost):
        if i==len(A):
            if not available:out.add(tuple(sorted(acc)));transport_costs.append(cost)
            return
        a=A[i]
        for b in sorted(set(available)):
            if b%a or not 2<=b//a<=n:continue
            rest=list(available);rest.remove(b)
            for p in paths(a,b):visit(i+1,tuple(rest),acc+p,cost+omega(b//a))
    visit(0,B,(),0)
    assert tuple(sorted(arcs)) in out
    sizes={len(v) for v in out}
    assert sizes==set(range(len(A),max(transport_costs)+1))
    for w in out:
        assert sparse(w)==P and imbal(w)==d
    for m in range(2,8):
        assert sum(all(b==m*a for a,b in v) for v in out)<=1
    return len(out),len(sizes)>1,sum(all(omega(b//a)==1 for a,b in v) for v in out)

def main():
    opts=[(1,2),(1,3),(1,4),(1,5),(1,6),(2,4),(2,6),(2,8),(3,6)]
    panels=flows=intervals=prime=0
    for j in range(1,4):
        for v in combinations_with_replacement(opts,j):
            a,b,c=check(v);panels+=1;flows+=a;intervals+=b;prime+=c
    a,b,c=check(((1,6),(2,10)))
    assert len(sparse(((1,6),(2,10))))>=10
    assert sparse(((1,6),(2,10)))==sparse(((1,10),(2,6)))
    print("panels / distinct representations / count intervals / prime representations / pairing case:",
          panels,flows,intervals,prime,a)
main()
