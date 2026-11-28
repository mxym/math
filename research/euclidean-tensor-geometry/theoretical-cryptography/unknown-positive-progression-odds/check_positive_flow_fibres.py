"""Independent exact finite flow-vs-product check over rational odds."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement

T={1,2,4}
CAP=5
F=tuple((a,q,m) for a in range(1,CAP+1) for q in sorted(T)
        for m in range(2,CAP//a+2))
def polynomial(factors):
    p=[1]
    for a,q,m in factors:
        r=[0]*(len(p)+(m-1)*a)
        for i,c in enumerate(p):
            if c:
                for j in range(m):r[i+j*a]+=c*q**j
        p=r
    return tuple(p)
def divergence(factors):
    c=Counter()
    for a,q,m in factors:
        c[(a,q)]-=1; c[(a*m,q**m)]+=1
    return {v:u for v,u in c.items() if u}
baseline=defaultdict(set)
for k in range(CAP+1):
    for fs in combinations_with_replacement(F,k):
        if sum((m-1)*a for a,q,m in fs)<=CAP:
            baseline[polynomial(fs)].add(fs)
def fibre(P,u,lengths=None):
    S={i for i,c in enumerate(P) if c}
    N=len(S); E={i+j for i in S for j in S}-{0}
    U={q**i for q in T for i in range(1,N+1)}
    V=sorted((a,w) for a in E for w in U)
    if set(u)-set(V): return set()
    H=defaultdict(list)
    for a,q in V:
        if a not in S or q not in T:continue
        for m in range(2,N+1):
            if lengths is not None and m not in lengths:continue
            if (m-1)*a in S:
                v=(m*a,q**m)
                assert v in V
                H[a,q].append(((a,q,m),v))
    W=sorted(set(u)|set(H)|{v for arcs in H.values() for _,v in arcs})
    inc=Counter(); out=[]
    results=set()
    def work(i):
        if i==len(W):
            if polynomial(out)==P:results.add(tuple(sorted(out)))
            return
        x=W[i]; req=inc[x]-u.get(x,0)
        if not 0<=req<=N-1-len(out):return
        arcs=H[x]
        for which in combinations_with_replacement(range(len(arcs)),req):
            for j in which:
                f,v=arcs[j]; out.append(f);inc[v]+=1
            work(i+1)
            for j in reversed(which):
                f,v=arcs[j]; out.pop();inc[v]-=1
    work(0)
    return results

amb=0; lengths_cases=0; false_cases=0
for P,fs in sorted(baseline.items()):
    U={tuple(sorted(divergence(s).items())) for s in fs}
    assert len(U)==1; u=dict(next(iter(U)))
    assert fibre(P,u)==fs
    if len(fs)>1:amb+=1
    for lengths in ({2},{2,3},{3,4,5}):
        assert fibre(P,u,lengths)=={s for s in fs if all(m in lengths for a,q,m in s)}
        lengths_cases+=1
    if len(P)>1:
        wrong=list(P); wrong[-1]+=1
        assert not fibre(tuple(wrong),u)
        false_cases+=1
# Two non-unit distinct odds, with one available folding edge.
P=polynomial(((1,2,4),))
assert fibre(P,divergence(((1,2,4),)))=={((1,2,4),),((1,2,2),(2,4,2))}
print("finite laws / ambiguous laws / length restrictions / exact rejections:",len(baseline),amb,lengths_cases,false_cases)
