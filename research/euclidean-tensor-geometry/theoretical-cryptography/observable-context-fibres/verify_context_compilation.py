#!/usr/bin/env python3
"""Compare two-pass context-quotient compilation with exact complete runs."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

E=tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
I=(1,0,0,1)
Z=(0,0,0,0)
def mul(A,B):
    return tuple(sum(A[2*i+l]*B[2*l+j] for l in range(2)) for i in range(2) for j in range(2))
def value(f,xs):
    return f if not xs else mul(f,mul(*xs) if len(xs)==2 else xs[0])
def conv(C,A):
    return tuple(sum(C[j][i]*A[j] for j in range(4)) for i in range(4))
def basis(xs, flatten=lambda v:v):
    echelon={}; ret=[]
    for x in xs:
        v=list(map(Q,flatten(x)))
        for j in sorted(echelon):
            v=[a-v[j]*b for a,b in zip(v,echelon[j])]
        if any(v):
            j=next(i for i,a in enumerate(v) if a)
            echelon[j]=[a/v[j] for a in v];ret.append(x)
    return ret
def flat(C): return sum(C,())

# Dictionaries indexed by occurrence, then state. Every rule is a pair
# (child states, matrix). Rule tokens in a run specify occurrence, state,
# and local rule number, so identical map tables do not identify runs.
CH=((),(),(0,1),(),(),(3,4),(2,),(6,5))
def test(seed):
    rng=Random(seed)
    mats=(I,Z,(0,1,1,0),(1,1,0,1),(1,0,1,1),(1,0,0,0),
          (0,0,0,-1),(Q(1,3),0,0,2))
    rules=[]; S=3
    for c in CH:
        R=[]
        for s in range(S):
            n=rng.randrange(4) if s!=0 else rng.randrange(1,4)
            R.append(tuple((tuple(rng.randrange(S) if (s or j) else 0 for _ in c),
                            rng.choice(mats)) for j in range(n)))
        rules.append(R)
    # Build raw runs without the context quotient or linear algebra.
    allruns={}
    for t,c in enumerate(CH):
        for s in range(S):
            raws=[]
            for j,(ss,f) in enumerate(rules[t][s]):
                for rr in product(*(allruns[u,g] for u,g in zip(c,ss))):
                    raws.append((value(f,tuple(v for v,w in rr)),
                                 ((t,s,j),)+sum((w for v,w in rr),())))
            allruns[t,s]=raws
    root=(len(CH)-1,0)
    byout=defaultdict(set)
    actual_c=defaultdict(set); actual_values=defaultdict(set)
    def unfold(t,data,hole=None,w=None):
        s,g=data[t]
        ss,f=rules[t][s][g]
        if t==hole:return w
        return value(f,tuple(unfold(u,data,hole,w) for u in CH[t]))
    for y,run in allruns[root]:
        byout[y].add(run)
        data={t:(s,j) for t,s,j in run}
        for t,(s,j) in data.items():
            a=(t,s)
            actual_c[a].add(tuple(unfold(root[0],data,t,e) for e in E))
            actual_values[a].add(unfold(t,data))
    live={root}; ro={}
    for t in reversed(range(len(CH))):
        for s in range(S):
            a=(t,s)
            if a in live:
                ro[a]=[(j,ss,f) for j,(ss,f) in enumerate(rules[t][s])
                                   if all(allruns[u,g] for u,g in zip(CH[t],ss))]
                for _,ss,_ in ro[a]: live.update(zip(CH[t],ss))
    assert set(actual_c)==live
    inside={}
    for a,rr in sorted(ro.items()):
        t,s=a
        inside[a]=basis(value(f,p) for j,ss,f in rr
                        for p in product(*(inside[u,g] for u,g in zip(CH[t],ss))))
    outs=defaultdict(list); outs[root]=[E]; spans={}
    for a in sorted(ro,reverse=True):
        t,s=a; C=basis(outs[a],flat); spans[a]=C
        assert all(Y in actual_c[a] for Y in C)
        assert len(C)==len(basis(actual_c[a],flat))
        for j,ss,f in ro[a]:
            for i,key in enumerate(zip(CH[t],ss)):
                if len(ss)==1:
                    outs[key].extend(tuple(conv(J,value(f,[e])) for e in E) for J in C)
                else:
                    sibling=(CH[t][1-i],ss[1-i])
                    for J,Y in product(C,inside[sibling]):
                        outs[key].append(tuple(conv(J,value(f,[e,Y] if i==0 else [Y,e])) for e in E))
    records={}; pairs=0; seen_ranks=0
    for a in sorted(ro):
        U=inside[a]; W=spans[a]; cols=[]; choose=[]
        for C in W:
            rows=list(zip(*(conv(C,b) for b in U)))
            B=basis(cols+rows)
            if len(B)>len(cols): cols=B; choose.append(C)
        def signature(x): return tuple(conv(C,x) for C in choose)
        A=list(actual_values[a])
        for x,y in product(A,repeat=2):
            assert (signature(x)==signature(y))==all(conv(C,x)==conv(C,y) for C in actual_c[a])
            pairs+=1
        t,s=a; dest={}
        for j,ss,f in ro[a]:
            children=tuple((u,g) for u,g in zip(CH[t],ss))
            for ks in product(*(records[u].keys() for u in children)):
                X=value(f,tuple(records[u][k][0] for u,k in zip(children,ks)))
                sig=signature(X)
                if sig not in dest:dest[sig]=[X,[],0]
                b=dest[sig]; c=1
                for u,k in zip(children,ks):c*=records[u][k][2]
                b[1].append((c,(t,s,j),tuple(zip(children,ks))))
                b[2]+=c
        assert len(dest)<=len(byout)**len(choose)
        records[a]=dest
    def unrank(a,sig,z):
        X,opts,count=records[a][sig]
        assert 0<=z<count
        for c,lab,ch in opts:
            if z<c:
                parts=[]
                for u,k in reversed(ch):
                    z,m=divmod(z,records[u][k][2]);parts.append(unrank(u,k,m))
                assert z==0
                return (lab,)+sum(reversed(parts),())
            z-=c
        assert False
    def parts(t,data):
        s,j=data[t]
        return ((t,s,j),)+sum((parts(u,data) for u in CH[t]),())
    # Independent rank from the stored ordered rule blocks, filtered by
    # explicit subtree memberships. Compose child ranks arithmetically.
    membership={}
    def checkrank(a,sig,run):
        D={t:(s,j) for t,s,j in run}; offset=0
        for c,lab,ch in records[a][sig][1]:
            t,s,j=lab
            if D[t]==(s,j) and all(parts(u[0],D) in membership[u,k] for u,k in ch):
                z=0
                for u,k in ch:
                    z=z*records[u][k][2]+checkrank(u,k,parts(u[0],D))
                return offset+z
            offset+=c
        assert False
    for a,bb in records.items():
        for k,(_,_,n) in bb.items():
            vals=[unrank(a,k,i) for i in range(n)]
            membership[a,k]=set(vals)
            assert len(membership[a,k])==n
            assert all(checkrank(a,k,x)==i for i,x in enumerate(vals))
    for k,(x,_,count) in records[root].items():
        assert len(byout[x])==count==len(membership[root,k])
        assert byout.pop(x)==membership[root,k]
        seen_ranks+=count
    assert not byout
    return pairs,seen_ranks

pairs=runs=0
for seed in range(80):
    a,b=test(seed);pairs+=a;runs+=b
print(f"PASS: 80 exact rational occurrence trees, {pairs} contextual comparisons, {runs} ranked full runs")
