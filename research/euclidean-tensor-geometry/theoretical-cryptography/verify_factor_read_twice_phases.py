#!/usr/bin/env python3
"""Exact read-twice dual graph, transfer, and weighted proxy regressions."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

class Q:
    def __init__(self,a=0,b=0):
        if isinstance(a,Q): self.a,self.b=a.a,a.b
        else: self.a,self.b=F(a),F(b)
    def __add__(self,u):
        q=Q(u);return Q(self.a+q.a,self.b+q.b)
    __radd__=__add__
    def __neg__(self):return Q(-self.a,-self.b)
    def __sub__(self,u):return self+-Q(u)
    def __mul__(self,u):
        q=Q(u);return Q(self.a*q.a+2*self.b*q.b,self.a*q.b+self.b*q.a)
    __rmul__=__mul__
    def __truediv__(self,k):return Q(self.a/k,self.b/k)
    def __eq__(self,u):
        q=Q(u);return self.a==q.a and self.b==q.b
    def __repr__(self):return f"Q({self.a},{self.b})"
def B(k):
    a=F(2)**(k//2)
    return Q(0,a) if k%2 else Q(a)
def pr(L):
    v=Q(1)
    for x in L:v=v*x
    return v

def bits(z):
    while z:
        r=z&-z;z^=r;yield r.bit_length()-1
def subs(V):
    L=tuple(V)
    for j in range(len(L)+1):
        for T in combinations(L,j):yield frozenset(T)
def reach(V,G):
    V=set(V)
    if not V:return set()
    r={V.pop()};p=list(r)
    while p:
        for x in G[p.pop()]&V:V.remove(x);r.add(x);p.append(x)
    return r
def comps(V,G):
    V=set(V)
    while V:
        C=reach(V,G);V-=C;yield frozenset(C)

def direct(n,M):
    return F(sum(1-2*(sum((x&z)==z for z in M)%2) for x in range(1<<n)),1<<n)
def clear(M):
    q=set(M);s=F(1)
    while any(x.bit_count()==1 for x in q):
        x=next(z for z in q if z.bit_count()==1)
        T=[m for m in q if m&x and m!=x]
        assert len(T)<=1
        if not T:return None
        z=T[0]^x
        s/=1<<z.bit_count()
        V=set()
        for w in q:
            if not (w&x):V.symmetric_difference_update([w&~z])
        q=V
    if 0 in q:q.remove(0);s=-s
    return sorted(q),s
def dual(M):
    D={}
    for i,z in enumerate(M):
        for b in bits(z):D.setdefault(b,[]).append(i)
    assert all(len(S)<=2 for S in D.values())
    E=[tuple(S) for S in D.values() if len(S)==2]
    inc=[[] for _ in M];G=[set() for _ in M]
    for i,(u,v) in enumerate(E):
        inc[u].append(i);inc[v].append(i);G[u].add(v);G[v].add(u)
    return E,inc,G
def contract(Fx):
    z=clear(Fx)
    if z is None:return None
    M,C=z;n=len(M)
    E,I,G=dual(M)
    ar=[v.bit_count() for v in M]
    neutral={i for i in range(n) if ar[i]==2 and len(I[i])==2}
    strong=set(range(n))-neutral
    weight={i:max(1,ar[i]-2) for i in strong}
    scalar=Q(C)*B(-len(E))
    fld={i:-B(2-2*ar[i]+len(I[i])) for i in strong}
    seen=set()
    for T in comps(range(n),G):
        if T<=neutral:
            if len(T)%2:return None
            scalar=scalar*2
            seen.update(j for i in T for j in I[i])
    def other(e,s):
        a,b=E[e];return b if s==a else a
    O=[];Eq=[]
    for u in sorted(strong):
        for e in I[u]:
            if e in seen:continue
            seen.add(e);a=other(e,u);L=0
            while a in neutral:
                e=next(i for i in I[a] if i!=e)
                assert e not in seen
                seen.add(e);a=other(e,a);L+=1
            if a==u:
                if L%2:fld[u]=-fld[u]
                else:scalar=scalar*B(1)
            elif L%2:
                fld[u]=-fld[u];Eq.append((u,a))
            else:O.append((u,a))
    assert len(seen)==len(E)
    Gq={i:set() for i in strong}
    for a,b in Eq:Gq[a].add(b);Gq[b].add(a)
    Cc=list(comps(strong,Gq));Rmap={a:i for i,C in enumerate(Cc) for a in C}
    Ef=[]
    for a,b in O:
        u,v=Rmap[a],Rmap[b]
        if u==v:scalar=scalar*B(1)
        else:Ef.append((u,v))
    scalar=scalar*B(len(Ef))
    W=[sum(weight[v] for v in C) for C in Cc]
    L=[pr(fld[v] for v in C) for C in Cc]
    return scalar,W,L,Ef,Cc,weight,O+Eq

def pp(W,L,E,U,m=None):
    m=sum(W[i] for i in U) if m is None else m
    out=[Q() for _ in range(m+1)]
    for T in subs(U):
        d=sum(W[i] for i in T)
        if d<=m:
            cut=sum((a in T)!=(b in T) for a,b in E)
            out[d]+=pr(L[i] for i in T)*B(-cut)
    return out

def log(P,m):
    A=[Q()];assert P[0]==1
    for j in range(1,m+1):
        A.append((P[j]*j-sum(A[k]*P[j-k]*k for k in range(1,j)))/j)
    return A
def proxy(W,E,C,weight,H,m):
    S=list(sorted(weight))
    I={i:[] for i in S}
    for j,(u,v) in enumerate(H):
        I[u].append(j);I[v].append(j)
    G=[];back=[];P={}
    for v in S:
        k=max(1,len(I[v]))
        assert k<=3*weight[v]
        L=list(range(len(G),len(G)+k));P[v]=L
        G.extend([set() for _ in L]);back.extend([v]*k)
        for a,b in zip(L,L[1:]):G[a].add(b);G[b].add(a)
    for j,(a,b) in enumerate(H):
        u=P[a][I[a].index(j)];v=P[b][I[b].index(j)]
        G[u].add(v);G[v].add(u)
    assert max(map(len,G),default=0)<=3
    maxw=3*m
    levels={frozenset([j]) for j in range(len(G))}
    out=set()
    for s in range(1,maxw+1):
        nexts=set()
        for X in levels:
            Z={back[i] for i in X}
            if sum(len(P[j]) for j in Z)==len(X):
                Y=frozenset(i for i,A in enumerate(C) if A<=Z)
                if sum(len(C[i]) for i in Y)==len(Z) and sum(W[i] for i in Y)<=m:
                    out.add(Y)
            if s==maxw:continue
            for j in set().union(*(G[i] for i in X))-X:nexts.add(X|{j})
        levels=nexts
        if not levels:break
    out.discard(frozenset())
    return out

def answer(M,check_proxy=None):
    A=contract(M)
    if A is None:return F(0),None
    scalar,W,L,E,C,weight,H=A
    U=frozenset(range(len(W)))
    Z=scalar*sum(pp(W,L,E,U))
    assert Z.b==0
    assert Z.a!=0
    if check_proxy:
        m=check_proxy
        V=proxy(W,E,C,weight,H,m)
        G=[set() for _ in W]
        for a,b in E: G[a].add(b);G[b].add(a)
        assert V=={S for S in subs(U) if S and sum(W[i] for i in S)<=m and len(reach(S,G))==len(S)}
        val=[Q() for _ in range(m+1)]
        for X in V:
            for Y in subs(X):
                T=log(pp(W,L,E,Y,m),m)
                val=[a+b*((-1)**(len(X)-len(Y))) for a,b in zip(val,T)]
        assert val==log(pp(W,L,E,U,m),m)
    return Z.a,A

def from_graph(ar,edges):
    M=[0 for a in ar];j=0
    for u,v in edges:
        M[u]|=1<<j;M[v]|=1<<j;j+=1
    for i,d in enumerate(ar):
        while M[i].bit_count()<d:M[i]|=1<<j;j+=1
        assert M[i].bit_count()==d
    assert len(set(M))==len(M)
    return j,M

def main():
    r=Random(370);good=zero=0
    for n in range(2,10):
        for i in range(25):
            allow=[z for z in range(1<<n) if z.bit_count()<=6]
            r.shuffle(allow);cnt=[0]*n;Qx=[]
            for v in allow:
                if len(Qx)>r.randrange(3,8):break
                if not all(cnt[j]<2 for j in bits(v)):continue
                Qx.append(v)
                for j in bits(v):cnt[j]+=1
            a,_=answer(Qx,2 if i%3==0 else None)
            assert a==direct(n,Qx)
            good+=1;zero+=a==0
    assert zero>0
    for l in (3,4,9,10):
        n,M=from_graph([2]*l,[(i,(i+1)%l) for i in range(l)])
        q,_=answer(M)
        assert (q==0)==(l%2==1) and q==direct(n,M)
    # A chain of 12 strong cubes through 11 odd neutral nodes.
    # After equality contraction its central cluster has degree 12.
    k=12
    E=[(i,k+i) for i in range(k)]+[(i,2*k+i) for i in range(k-1)]+[(i+1,2*k+i) for i in range(k-1)]
    n,M=from_graph([3]*(2*k)+[2]*(k-1),E)
    z,A=answer(M,2)
    _,W,_,F0,_,_,_=A
    assert z>0 and max(W)==k and sum(k-1 in e for e in F0)<=k
    assert max(sum(i in e for e in F0) for i in range(len(W)))==k
    # Large arity is allowed; proxies need only visit its whole support
    # when the interpolation order reaches the site's weight.
    n,M=from_graph([13]+[2]*13,[(0,i) for i in range(1,14)])
    q,A=answer(M,2)
    assert A[1].count(11)==1 and q>0
    print("PASS",good,"exact read-two ANFs;",zero,"zeros; odd/even cycles, degree-12 equality cluster, arity-13 proxy")

if __name__=="__main__":
    main()
