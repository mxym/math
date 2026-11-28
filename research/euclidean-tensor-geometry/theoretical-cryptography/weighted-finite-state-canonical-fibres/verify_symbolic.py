#!/usr/bin/env python3
from collections import defaultdict, deque
from fractions import Fraction
from itertools import product
from random import Random

def build(E,final,start):
    n=len(E);z=frozenset({(start,(-1,)*n)})
    S=[z];loc={z:0};T=[];accept=set()
    for i,U in enumerate(S):
        D=defaultdict(set)
        for v,p in U:
            if v in final and all(c<0 for c in p):accept.add(i)
            if p[v]==-2:continue
            for a,w in E[v].items():
                for q in [-2]+([a] if a>=p[v] else []):
                    x=list(p);x[v]=q
                    D[a].add((w,tuple(x)))
        moves={}
        for a,C in D.items():
            V=frozenset(C)
            if V not in loc:loc[V]=len(S);S.append(V)
            moves[a]=loc[V]
        T.append(moves)
    cand=set(accept)
    while True:
        D={u for u,M in enumerate(T) if any(v in cand for v in M.values())}
        if D<=cand:break
        cand|=D
    keep={v:{a:w for a,w in T[v].items() if w in cand} for v in cand}
    return keep,accept,len(T)

def cycle_words(T):
    def reach(u):
        seen={u};Q=[u]
        for v in Q:
            for w in T[v].values():
                if w not in seen:seen.add(w);Q.append(w)
        return seen
    R={u:reach(u) for u in T}
    ints={v:[(a,w) for a,w in M.items() if v in R[w]] for v,M in T.items()}
    assert all(len(x)<=1 for x in ints.values())
    out={}
    for v,r in ints.items():
        if not r:continue
        Q=[];w=v
        while True:
            (a,w),=ints[w];Q.append(a)
            if w==v:break
            assert len(Q)<len(T)
        out[v]=tuple(Q)
    return out

def take(T,v,p):
    for a in p:
        if v not in T or a not in T[v]:return None
        v=T[v][a]
    return v

def ordered(E,w,s=0):
    P=[[] for _ in E]
    for a in w:
        if a not in E[s]:return False
        P[s].append(a);s=E[s][a]
    return all(A[:-1]==sorted(A[:-1]) for A in P)

def shortcut(T,cyc,W):
    n=len(W[0]);cur=0;p=();skips=queries=0
    def E(P):return any(w[:len(P)]==P for w in W)
    def L(P):return any(w[:len(P)]<P for w in W)
    while len(p)<n:
        if cur in cyc:
            c=cyc[cur];a,b=0,(n-len(p))//len(c)+1
            while b-a>1:
                k=(b+a)//2;q=p+c*k;queries+=2
                if not L(q) and E(q):a=k
                else:b=k
            if a:skips+=a;p+=c*a
            if len(p)==n:break
            R=len(c)
        else:R=1
        old=cur
        for j in range(R):
            if len(p)==n:break
            a=next(a for a in sorted(T[cur]) if E(p+(a,)))
            p+=(a,);cur=T[cur][a]
            if cur not in cyc or old not in cyc:break
            if old!=cur and cur not in {take(T,old,cyc[old][:i]) for i in range(len(cyc[old]))}:break
        if old in cyc and len(p)<n:assert old!=cur
    assert p==min(W)
    return skips,queries

r=Random(6126)
trim=tot=proof=skip=qsum=0
for _ in range(80):
    n=r.randrange(1,4)
    E=[{a:r.randrange(n) for a in range(2) if r.randrange(5)} for i in range(n)]
    F={i for i in range(n) if r.randrange(2)}
    T,accept,N=build(E,F,0);C=cycle_words(T)
    trim+=len(T);tot+=N
    W=[((),0,0)]
    weights={(v,a):r.randrange(-4,5) for v in range(n) for a in E[v]}
    for i in range(9):
        Q=defaultdict(list)
        for p,v,weight in W:
            x=take(T,0,p)
            assert (x in accept)==(v in F and ordered(E,p))
            if x in accept:Q[weight].append(p)
        for Wt in Q.values():
            d,f=shortcut(T,C,Wt);proof+=1;skip+=d;qsum+=f
        W=[(p+(a,),w,weight+weights[v,a]) for p,v,weight in W for a,w in E[v].items()]
print("reachable DFA states / trim states / exact fibres / skipped cycles / binary queries:",
      tot,trim,proof,skip,qsum)

# A lex successor at a binary horizon with one loop of each distinct label.
# A larger word first differs at an a whose remaining suffix still admits a b.
large=0
for M in range(16,117):
    n=2**M+99;r=2**(M//2)+31;a=n-r
    lo=[(0,a),(1,r)]
    hi=[(0,a-1),(1,1),(0,1),(1,r-1)]
    total=lambda W:(sum(k for _,k in W),sum(s*k for s,k in W))
    assert total(lo)==total(hi)==(n,r)
    assert a-1>=0 and hi[0]==(lo[0][0],lo[0][1]-1)
    # The whole later start lies in the old b block and cannot diverge upward.
    assert hi[1]==(1,1) and hi[2][0]<hi[3][0]
    large+=1
print("unexpanded binary-horizon successor fixtures:",large)
