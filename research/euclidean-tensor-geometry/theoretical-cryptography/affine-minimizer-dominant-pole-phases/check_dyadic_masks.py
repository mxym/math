#!/usr/bin/env python3
"""Independently build and test the linear-size dyadic graph masks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def instance(m):
    # A horizontal label is (block, position). C follows its horizontal edge.
    blocks = [[(j, i) for i in ([1,2] if j==0 else [1,2,0])] for j in range(m)]
    core = []
    for block in blocks:
        for h, g in zip(block,block[1:]+block[:1]):
            core += [(('L',h),('R',h)), (('R',h),('C',h)), (('C',h),('L',g))]
    wires = []
    paths = [((j,1),(j,2),(j+1,0)) if j<m-1 else ((j,1),(j,2))
             for j in range(m)]
    for j,path in enumerate(paths):
        for k,(h,g) in enumerate(zip(path,path[1:])):
            b = (j,k)
            u,a,c,v = ('R',h),('A',b),('B',b),('L',g)
            wires.append((j, [(u,a),(a,c),(c,v),(a,('I',b)),(c,('J',b))]))
    E=core+[e for j,W in wires for e in W]
    V=sorted(set(x for e in E for x in e))
    num={v:i for i,v in enumerate(V)}
    return blocks,paths,wires,core,E,V,num


def mkroot(p, x):
    while p[x] != x:
        x = p[x]
    return x


def isforest(n, E):
    p=list(range(n))
    for u,v in E:
        a,b=mkroot(p,u),mkroot(p,v)
        if a==b: return False
        p[a]=b
    return True


def cost(L, a, A):
    p=list(range(len(a))); y=2*sum(a)
    for w,u,v in sorted(((L-a[u]-a[v],u,v) for u,v in A),reverse=True):
        if w<=0: break
        i,j=mkroot(p,u),mkroot(p,v)
        if i!=j:
            p[i]=j
            y+=w
    return y


def width(A,n):
    # Actual graph elimination, not a reproduction of the proposed bags.
    W={i:set() for i in range(n)}
    for u,v in A:
        W[u].add(v); W[v].add(u)
    result=0
    while W:
        v=min(W,key=lambda z:(len(W[z]),z))
        N=W.pop(v)
        result=max(result,len(N))
        for w in N:
            W[w].remove(v)
            W[w].update(N-{w})
    return result


rng=Random(328771)
sizes=schedules=face_checks=out_checks=asset_widths=0
previous=None
for m in range(1,27):
    blocks,paths,wires,core,E,V,num=instance(m)
    n=len(V)
    A=[(num[u],num[v]) for u,v in E]
    assert n==17*m-7 and len({frozenset(e) for e in E})==len(E)
    assert max(Counter(v for e in E for v in e).values())==3
    assert width(A,n)<=2 and width(A+[(n,j) for j in range(n)],n+1)<=3
    asset_widths+=2

    L=2**m
    bs=[]
    v=0
    for j in range(m):
        v=(L-v)//2
        assert 2*v+(bs[-1] if bs else 0)==L
        bs.append(v)
    ts=bs[::-1]
    ep={}
    x={u:0 for u in V}
    for j,P in enumerate(paths):
        s=0
        for h in P:
            ep[h]=j
            x[('L',h)]=s
            s+=ts[h[0]]
            x[('R',h)]=L-s
        assert s==L
    degrees=Counter()
    pvals={}
    for u,v in core:
        w=L-bs[ep[u[1]]] if u[0]=='L' and v[0]=='R' else L
        pvals[(u,v)]=w
        degrees[u]+=w; degrees[v]+=w
    for j,W in wires:
        a,b=W[1]
        x[a]=L-x[W[0][0]]
        x[b]=L-x[a]
        assert x[b]+x[W[2][1]]==L and 0<x[a]<L and 0<x[b]<L
        for e,w in zip(W,(bs[j],L-bs[j],bs[j],L,L)):
            pvals[e]=w
            for u in e:
                degrees[u]+=w
    slack={('I',(j,k)) for j,P in enumerate(paths) for k in range(len(P)-1)}
    slack|={('J',(j,k)) for j,P in enumerate(paths) for k in range(len(P)-1)}
    slack|={('L',P[0]) for P in paths}|{('R',P[-1]) for P in paths}
    assert {u for u in V if degrees[u]<2*L}==slack
    assert all(degrees[u]<=2*L for u in V) and all(x[u]==0 for u in slack)
    h_num=sum(pvals.values())
    h=Q(h_num,L)
    assert h.denominator==L
    assert h==Q(44*m,3)-Q(55,9)+Q((-1)**m,9*L)
    assert h_num==(15*m-6)*L-sum(bs)
    if previous is not None:
        assert 2*h+previous==44*m-33
        assert 2*n+(17*(m-1)-7)+1==51*m-37
    previous=h

    high={}
    for block in blocks:
        for i,g in zip(block,block[1:]+block[:1]):
            high[('C',i)]=L-ts[i[0]]-max(x[('R',i)],x[('L',g)])
    assert len([w for w in high.values() if w>0])==m and min(high.values())==0
    assert x[('L',(0,2))]%2==1
    for options in range(14):
        z=x.copy()
        for c,b in high.items():
            z[c]=0 if options==0 else b if options==1 else rng.randrange(b+1)
        assert all(0<=r<=L for r in z.values())
        bb=[z[v] for v in V]
        assert cost(L,bb,A)==h_num
        face_checks+=1
    for c,b in high.items():
        z=x.copy(); z[c]=b+1
        assert z[c]<=L and cost(L,[z[v] for v in V],A)>h_num
        out_checks+=1

    # For small sizes enumerate the actual joint support and verify its
    # weighted average edgewise. Larger fixtures use deterministic sampling.
    omit_options=list(product(*blocks)) if m<=4 else None
    wire_options=list(product((0,1),repeat=len(wires))) if m<=4 else None
    if m<=4:
        schedule_iter=product(omit_options,wire_options)
    else:
        schedule_iter=((tuple(rng.choice(b) for b in blocks),
                        tuple(rng.randrange(2) for w in wires)) for _ in range(20))
    exactmean=Counter()
    for omitted,Wbits in schedule_iter:
        removed={(('L',o),('R',o)) for o in omitted}
        F=[e for e in core if e not in removed]
        prob=Q(1)
        for o in omitted: prob*=Q(bs[ep[o]],L)
        for bit,(j,W) in zip(Wbits,wires):
            F.extend(W[3:])
            F.extend([W[0],W[2]] if bit else [W[1]])
            prob*=Q(bs[j] if bit else L-bs[j],L)
        assert prob>0 and isforest(n,[(num[u],num[v]) for u,v in F])
        assert 2*sum(x.values())+sum(L-x[u]-x[v] for u,v in F)==h_num
        if m<=4:
            for e in F: exactmean[e]+=prob
        schedules+=1
    if m<=4:
        assert all(exactmean[e]==Q(pvals[e],L) for e in E)
    sizes+=1

print("Dyadic graph sizes / certified elimination widths / actual forest schedules:",sizes,asset_widths,schedules)
print("Optimizing box controls / strict connector departures / largest phase exponent:",face_checks,out_checks,26)

# Solve the local exchange constraints and compare with exhaustive forest
# optimization. Full integer panels include zeros, ties and disconnected B.
def exchange_ok(n, E, chosen, w):
    if any(w[i]<0 for i in chosen):
        return False
    adj=[[] for _ in range(n)]
    for i in chosen:
        a,b=E[i]
        adj[a].append((b,w[i]))
        adj[b].append((a,w[i]))
    for i,(u,v) in enumerate(E):
        if i in chosen:
            continue
        stack=[(u,-1,None)]
        bound=None
        while stack:
            a,parent,c=stack.pop()
            if a==v:
                bound=c
                break
            for b,y in adj[a]:
                if b!=parent:
                    stack.append((b,a,y if c is None else min(c,y)))
        if w[i]>(0 if bound is None else bound):
            return False
    return True


simple_cases=[
     ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)),
     ((0,1),(1,2),(2,3),(3,0)),
     ((0,1),(0,2),(1,2),(2,3)),
     ((0,1),(2,3)),
     ((0,1),(1,2),(2,3)),
     ()]
points=forests=zero_witnesses=0
for E in simple_cases:
    Fs=[]
    for bits in product((0,1),repeat=len(E)):
        B=frozenset(i for i,b in enumerate(bits) if b)
        if isforest(4,[E[i] for i in B]):
            Fs.append(B)
    for a in product(range(5),repeat=4):
        w=[4-a[u]-a[v] for u,v in E]
        best=max(sum(w[i] for i in B) for B in Fs)
        for B in Fs:
            actual=sum(w[i] for i in B)==best
            local=exchange_ok(4,E,B,w)
            assert actual==local,(E,a,B,w)
            forests+=1
            zero_witnesses+=actual and any(w[i]==0 for i in B)
        points+=1
print("Sparse exchange profiles / full forest comparisons / optimal zero-edge selections:",
      points,forests,zero_witnesses)
