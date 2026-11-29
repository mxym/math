#!/usr/bin/env python3
"""Exact typed occurrence and trigger checks for bounded three-body mass."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import factorial, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

def sets(S,kmax=None):
    V=sorted(S)
    for k in range((len(V) if kmax is None else min(kmax,len(V)))+1):
        yield from map(frozenset,combinations(V,k))

def compatible(S):return len({i for i,x in S})==len(S)
def probability(S,P):return prod(P[u] for u in S) if compatible(S) else F(0)

def simpl(terms,W,m):
    out=defaultdict(int)
    for S,a in terms.items():
        if any(x not in W[i] for i,x in S):continue
        U=frozenset((i,x) for i,x in S if len(W[i])!=1)
        out[U]=(out[U]+a)%m
    return {S:a for S,a in out.items() if a}

def merge(*arrays,m):
    out=defaultdict(int)
    for D in arrays:
        for S,a in D.items():out[S]=(out[S]+a)%m
    return {S:a for S,a in out.items() if a}

def split_orders(terms):return [{S:a for S,a in terms.items() if (len(S)==3)==b} for b in (False,True)]
def codegrees(E,P,k):
    out=defaultdict(F)
    for e in E:
        for a in combinations(e,k):
            S=frozenset(a); out[S]+=probability(e-S,P)
    return out

def branch(H,W):
    opts=[list(x for x in Wi if (i,x) in H)+[None] for i,Wi in enumerate(W)]
    for K in product(*opts):
        z=F(1); out=[]
        for i,(x,Wi) in enumerate(zip(K,W)):
            if x is not None:
                z*=Wi[x]; out.append({x:F(1)})
            else:
                d={v:q for v,q in Wi.items() if (i,v) not in H}
                u=sum(d.values())
                assert u>0
                z*=u; out.append({v:q/u for v,q in d.items()})
        yield z,out
def type_law(W):return {(i,x):p for i,Wi in enumerate(W) if len(Wi)>1 for x,p in Wi.items() if x}

def group_triggers(E,P,threshold):
    D=codegrees(E,P,2)
    G={a for a,w in D.items() if w>threshold}
    triggers=defaultdict(lambda:defaultdict(int)); stable={}
    for e,q in E.items():
        A=[a for a in G if a<e]
        if A:triggers[min(A,key=lambda a:tuple(sorted(a)))][e-min(A,key=lambda a:tuple(sorted(a)))]=q
        else:stable[e]=q
    return G,dict(triggers),stable

def restrict_triggers(gr,W,m):
    D={}; L={}
    for S,body in gr.items():
        if any(x not in W[i] for i,x in S):continue
        U=frozenset((i,x) for i,x in S if len(W[i])>1)
        b=simpl(body,W,m)
        if not b:continue
        if len(U)==2:D[U]=b
        else:
            L=merge(L,{A|U:q for A,q in b.items()},m=m)
    return D,L

def tree_count(C,E):
    if len(C)<2:return 0
    inside=[e for e in E if e<=C]
    t=0
    for F0 in combinations(inside,len(C)-1):
        v=set([next(iter(C))])
        while True:
            p=v|set().union(*(a for a in F0 if v&a))
            if p==v:break
            v=p
        t+=v==set(C)
    return t

def trigger_majorant(G):
    @lru_cache(None)
    def maj(W):
        if not W:return 1
        u=min(W)
        return sum((1<<(len(C)-1))*tree_count(C,G)*maj(W-C)
                   for C in sets(W) if len(C)>=2 and u in C)
    return maj

def prod_shift(a,b,m):
    out=[0]*m
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[(i+j)%m]+=x*y
    return out

def gammas(G,W,g,m):
    ans=[0]*m
    for B in sets(W):
        ex=sum(g[a] for a in G if a<=B)%m
        ans[ex]+=(-1)**(len(W)-len(B))
    return ans

def check_trigger_table(G,phase,P,m):
    # Pointwise majorant in the group algebra, hence also after evaluation
    # at any m-th root. Isolated supports vanish before further recursion.
    W={u for a in G for u in a}
    M=trigger_majorant(frozenset(G)); trials=0
    mass=sum(probability(a,P) for a in G)
    weights=F(0); mt=F(0)
    for S in sets(W):
        if not compatible(S):continue
        V=gammas(G,S,phase,m)
        assert sum(map(abs,V))<=M(S)
        mt+=(1<<len(S))*M(S)*probability(S,P)
        if S and any(not any(u in a and a<=S for a in G) for u in S):
            assert not any(V)
        else:
            weights+=(1<<len(S))*probability(S,P)
        trials+=1
    assert weights<=mt<=2**(150*mass).__ceil__()
    return trials

def value(terms,word,m):return sum(a for S,a in terms.items() if S<=word)%m

def matching_sets(E):
    if not E:
        yield []
        return
    e,*tail=E
    yield from matching_sets(tail)
    b={i for i,x in e}
    for B in matching_sets([a for a in tail if not b.intersection(i for i,x in a)]):
        yield [e]+B

def match_poly(E,W,m):
    ans=[0]*m
    for S in matching_sets([e for e in E if e<=W]):
        a=[1]+[0]*(m-1)
        for e in S:
            c=[0]*m; c[0]-=1; c[E[e]]+=1
            a=prod_shift(a,c,m)
        ans=[a0+b0 for a0,b0 in zip(ans,a)]
    return ans

def fixture(rng,kind):
    m=(3,4,6)[kind%3]
    # Explicit type identities (block index, category).
    if kind%5==0:
        n=6
        W=[{0:F(1)-p,1:p} for p in (F(1,512),F(1,512),F(1,32),F(1,32),F(1,128),F(1,128))]
        T=[(0,1,2),(0,1,3),(2,4,5)]
    elif kind%5==1:
        n=7
        W=[{0:F(255,256),1:F(1,256)} for _ in range(n)]
        T=[(0,1,2),(0,1,3),(2,4,5),(4,5,6),(2,3,4)]
    elif kind%5==2:
        n=7
        W=[{0:1-p,1:p} for p in (F(1,1000),F(1,300),F(1,300),F(1,32),F(1,32),F(1,32),F(1,128))]
        T=[(0,i,j) for i in (1,2) for j in (3,4,5)]+[(3,4,6)]
    elif kind%5==3:
        n=5
        W=[{0:F(13,20),1:F(1,4),2:F(1,10)} for _ in range(n)]
        T=list(combinations(range(n),3))
    else:
        n=5
        W=[{0:F(506,512),1:F(1,512),2:F(5,512)} for _ in range(n)]
        T=list(combinations(range(n),3))
    E={}
    for e in T:
        S=frozenset((i,rng.choice(list(W[i])[1:])) for i in e)
        E[S]=rng.randrange(1,m)
    for i,j in combinations(range(n),2):
        S=frozenset([(i,1),(j,1)])
        if rng.randrange(2):E[S]=rng.randrange(1,m)
    for i in range(n):E[frozenset([(i,1)])]=rng.randrange(1,m)
    return E,W,m

def integrated(rng):
    branches=high1=high2=trig=states=badcases=tree=match2=0
    # Toy exact thresholds exercise the cases without the huge uniform bounds.
    tau=F(1,16)
    for k in range(25):
        full,W,m=fixture(rng,k)
        K=max(map(len,W)); low,E=split_orders(full); P=type_law(W)
        mu=sum(probability(e,P) for e in E)
        D=codegrees(E,P,1)
        H1={next(iter(a)) for a,q in D.items() if q>tau/K**4}
        assert sum(P[u] for u in H1)<=3*mu*K**4/tau
        high1+=bool(H1)
        prob1=F(0)
        direct=defaultdict(F); reconstructed=defaultdict(F); errbound=F(0)
        tag=lambda w:(sum(i+x for i,x in w)%7, sum(i*x for i,x in w)%5)
        for word in product(*[[(i,x) for x in Wi] for i,Wi in enumerate(W)]):
            word=frozenset(word); pr=prod(W[i][x] for i,x in word)
            direct[tag(word),value(full,word,m)]+=pr
        for p1,A in branch(H1,W):
            prob1+=p1; Q=type_law(A)
            low1,E1=split_orders(simpl(full,A,m))
            mu1=sum(probability(e,Q) for e in E1)
            assert mu1<=K**3*mu
            G,groups,S=group_triggers(E1,Q,tau/K)
            l=sum(probability(a,Q) for a in G)
            assert l<=3*K*mu1/tau
            H2={u for u in Q if sum(probability(a-{u},Q) for a in G if u in a)>F(1,256*K)}
            assert sum(Q[u] for u in H2)<=512*K*l
            high2+=bool(H2)
            prob2=F(0)
            for p2,A2 in branch(H2,A):
                branches+=1; prob2+=p2; B=type_law(A2)
                D2,L2=restrict_triggers(groups,A2,m)
                Kl,Sl=split_orders(simpl(S,A2,m))
                base=merge(simpl(low1,A2,m),L2,Kl,m=m)
                mass=sum(probability(e,B) for e in Sl)
                assert mass<=K**6*mu
                assert max(codegrees(Sl,B,1).values(),default=0)<=tau
                assert max(codegrees(Sl,B,2).values(),default=0)<=tau
                assert sum(probability(e,B) for e in D2)<=K*K*l
                assert all(sum(probability(a-{u},B) for a in D2 if u in a)<=F(1,256) for u in B)
                trig+=bool(D2)
                overlaps=[]
                for e,f in combinations(Sl,2):
                    if e&f and compatible(e|f):
                        U=e|f
                        pp=probability(U,B)
                        assert sum(probability(h-U,B) for h in Sl if compatible(h|U))<=mass+20+64*tau
                        overlaps.append((U,pp))
                nu=sum(p for _,p in overlaps)
                assert nu<=6*mass*tau
                matchweights=defaultdict(F)
                for X in matching_sets(list(Sl)):
                    matchweights[len(X)]+=2**len(X)*prod(probability(e,B) for e in X)
                assert all(w<=(2*mass)**k/factorial(k) for k,w in matchweights.items())
                match2+=bool(matchweights.get(2))
                exerr=F(0)
                for x in product(*[[(i,x) for x in Wi] for i,Wi in enumerate(A2)]):
                    word=frozenset(x)
                    pr=prod(A2[i][x] for i,x in word); states+=1
                    g={a:value(body,word,m) for a,body in D2.items()}
                    pe=sum(g[a] for a in D2 if a<=word)%m
                    d0=value(base,word,m)
                    assert value(full,word,m)==(d0+pe+value(Sl,word,m))%m
                    if D2:
                        tree+=check_trigger_table(D2,g,B,m)
                        Z=[0]*m
                        v={u for a in D2 for u in a}&word
                        for S0 in sets(v):
                            X=gammas(D2,S0,g,m)
                            Z=[x+y for x,y in zip(Z,X)]
                        assert Z==[int(j==pe) for j in range(m)]
                    M=match_poly(Sl,word,m)
                    T0=[int(j==value(Sl,word,m)) for j in range(m)]
                    active=[e for e in Sl if e<=word]
                    bad=any(e&f for e,f in combinations(active,2))
                    if not bad:assert M==T0
                    else:badcases+=1
                    exerr+=pr*sum(abs(x-y) for x,y in zip(M,T0))
                    for j,a in enumerate(M):
                        if a:reconstructed[tag(word),(d0+pe+j)%m]+=p1*p2*pr*a
                if not nu:assert not exerr
                assert exerr<=nu*(1+2**(4*mass+80+256*tau).__ceil__())
                errbound+=p1*p2*exerr
            assert prob2==1
        assert prob1==1
        assert sum(abs(direct[k]-reconstructed[k]) for k in set(direct)|set(reconstructed))<=errbound
    assert min(high1,high2,trig,badcases,tree,match2)>0
    return branches,high1,high2,trig,states,badcases,tree,match2

def triple_pivot():
    counts=[]
    for n in range(1,8):
        T=lambda i,j,k:(int(i<=j)+int(j<=k)+int(k<=i))&1
        assert all(T(i,i,i) for i in range(n))
        assert all(not T(i,j,k) for i,j,k in product(range(n),repeat=3)
                   if len({i,j,k})==2)
        edges=[[sum(T(i,j,k)<<k for k in range(n)) for j in range(n)] for i in range(n)]
        L=[0]*n
        cnt=0
        for x in range(1<<n):
            for j in range(n):
                v=0
                for i in range(n):
                    if x>>i&1:v^=edges[i][j]
                L[j]=v
            for y in range(1<<n):
                v=0
                for j in range(n):
                    if y>>j&1:v^=L[j]
                cnt+=(v==0)
        a=F(cnt,1<<(2*n))
        assert F(1,8)<=a<=F(1,8)+F(7,1<<(n+2))
        counts.append(str(a))
    return counts

if __name__=="__main__":
    nums=integrated(Random(950228))
    print("PASS:",nums,"[branches, singleton fixtures, pair hubs, live trigger branches,"
          " words, bad overlap words, pointwise tree tests, matching size>=2 branches];",
          "triple pivot biases",", ".join(triple_pivot()))
