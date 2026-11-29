#!/usr/bin/env python3
"""Exact small checks for branch contractions of affine Clifford-phase tables."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random
from math import prod

if not __debug__:
    raise RuntimeError("Run without -O")

ZERO,ONE=(0,0,0,0),(1,0,0,0)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(a,b):
    return tuple(x*b for x in a)


def monomial(j):
    a=[0]*4
    j%=8
    a[j%4]=1 if j<4 else -1
    return tuple(a)


def mul(a,b):
    z=[0]*4
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            p=(j+k)%8
            z[p%4]+=x*y if p<4 else -x*y
    return tuple(z)


def acc(xs):
    z=ZERO
    for x in xs:
        z=add(z,x)
    return z


def inv(a):
    assert a[1]==a[3]==0
    d=a[0]*a[0]+a[2]*a[2]
    return F(a[0],d),0,F(-a[2],d),0


def invert(A):
    n=len(A)
    B=[a[:]+[ONE if i==j else ZERO for j in range(n)] for i,a in enumerate(A)]
    for i in range(n):
        j=next(j for j in range(i,n) if B[j][i]!=ZERO)
        B[i],B[j]=B[j],B[i]
        u=inv(B[i][i])
        B[i]=[mul(x,u) for x in B[i]]
        for j in range(n):
            if i!=j and B[j][i]!=ZERO:
                q=scale(B[j][i],-1)
                B[j]=[add(x,mul(q,y)) for x,y in zip(B[j],B[i])]
    return [row[n:] for row in B]


def span(xs):
    out=[0]
    for x in xs:
        out+=[x^u for u in out]
    return out


def polar(a,b,q):
    return ((q[a^b]-q[a]-q[b]+q[0])%4)//2


def comp(U,W):
    # Tiny replay of a complement; the theorem computes bases by elimination.
    seen=set(W)
    basis=[]
    for u in U:
        if u not in seen:
            basis.append(u)
            seen|={u^v for v in seen}
    return span(basis)


def tr(a):
    if len(a)==1:
        return a[0]
    k=len(a)//2
    return tr(a[:k]),tr(a[k:])


def rank(rows):
    B={}
    for v in rows:
        while v:
            k=v.bit_length()
            if k not in B:
                B[k]=v
                break
            v^=B[k]
    return len(B)


rng=Random(20261129)
connectivities=0
for rep in range(112):
    m=rng.randrange(1,8)
    full=(1<<m)-1
    k=rng.randrange(m+1)
    dim=[]
    for _ in range(k):
        dim.append(rng.choice([j for j in range(1,1<<m) if j not in span(dim)]))
    D=span(dim)
    n=len(D)
    bvec=[rng.randrange(-3,5) for _ in range(m)]
    a0=rng.randrange(1<<m)
    u=[rng.randrange(4) for _ in range(k)]
    e=[(i,j) for i in range(k) for j in range(i) if rng.randrange(2)]
    q={z:(sum(u[i] for i in range(k) if a>>i&1)+
            2*sum((a>>i&1)*(a>>j&1) for i,j in e)+rep)%4 for a,z in enumerate(D)}
    tab={a0^z:monomial(2*q[z]) for z in D}

    @lru_cache(None)
    def data(S):
        C=full^S
        U=[u for u in D if u&C==0]
        W=[w for w in D if w&S==0]
        assert {u^w for u in U for w in W}<=set(D)
        roots=comp(D,[u^w for u in U for w in W])
        Y=comp(U,[u for u in U if all(not polar(u,w,q) for w in W)])
        Z=comp(W,[w for w in W if all(not polar(u,w,q) for u in U)])
        assert len(Y)==len(Z)
        rows=[(a0^a^u)&S for a in roots for u in Y]
        cols=[(a0^a^w)&C for a in roots for w in Z]
        assert len(rows)==len(set(rows))==len(cols)==len(set(cols))
        P=invert([[tab.get(r^c,ZERO) for c in cols] for r in rows])
        return rows,cols,P

    def contracted(T,l):
        if isinstance(T,int):
            S=1<<T
            _,C,_=data(S)
            return S,[add(tab.get(c,ZERO),mul(tab.get(c^S,ZERO),monomial(l*bvec[T]))) for c in C]
        S1,X=contracted(T[0],l)
        S2,Y=contracted(T[1],l)
        S=S1^S2
        R1,_,A=data(S1)
        R2,_,B=data(S2)
        _,C,_=data(S)
        # Compute X^T A and Y^T B first; valid reuse across all parent columns.
        X1=[acc(mul(x,A[i][j]) for i,x in enumerate(X)) for j in range(len(X))]
        Y1=[acc(mul(y,B[i][j]) for i,y in enumerate(Y)) for j in range(len(Y))]
        return S,[acc(mul(mul(X1[i],Y1[j]),tab.get(r^s^c,ZERO))
                      for i,r in enumerate(R1) for j,s in enumerate(R2)) for c in C]

    nodes=list(range(m))
    rng.shuffle(nodes)
    tree=tr(nodes)
    for l in (range(8) if rep<18 else (0,rng.randrange(1,8))):
        S,(x,)=contracted(tree,l)
        assert S==full and x==acc(mul(a,monomial(l*sum(bvec[i] for i in range(m) if z>>i&1)))
                                  for z,a in tab.items())
    if m<6:
        f=[len(data(S)[0]).bit_length()-1 for S in range(1<<m)]
        for S,T in product(range(1<<m),repeat=2):
            assert f[S]+f[T]>=f[S|T]+f[S&T]
            assert f[S]==f[full^S]
            connectivities+=1


def ternary(h):
    n=(3**(h+1)-1)//2
    return n,[(i,(i-1)//3) for i in range(1,n)]


def crossing(G,S):
    return [(u,v) if u in S else (v,u) for u,v in G if (u in S)!=(v in S)]


def mgg(t):
    edges=set()
    for x,y in product(range(t),repeat=2):
        for a,b in ((x+2*y,y),(x+2*y+1,y),(x,y+2*x),(x,y+2*x+1)):
            u,v=x*t+y,(a%t)*t+b%t
            if u!=v:
                edges.add(tuple(sorted((u,v))))
    return sorted(edges)


width_checks=0
for h,t in ((1,2),(2,2),(2,3),(3,3)):
    n,E=ternary(h)
    k=t*t
    local=mgg(t)
    G=[(u*k+a,u*k+b) for u in range(n) for a,b in local]
    G +=[(u*k+a,v*k+a) for u,v in E for a in range(k)]
    children=[[u] for u in range(n)]
    for u,v in reversed(E):
        children[v]+=children[u]
    for u,v in E:
        S={w*k+a for w in children[u] for a in range(k)}
        M=crossing(G,S)
        assert len(M)==k
    for _ in range(48):
        order=list(range(n*k))
        rng.shuffle(order)
        C=[0]*n
        S=set()
        marked=set()
        for u in order:
            S.add(u)
            v=u//k
            C[v]+=1
            if C[v]!=(k+1)//2:
                continue
            marked.add(v)
            e0=crossing(E,marked)
            if len(e0)<h:
                continue
            edges=crossing(G,S)
            assert len(edges)>0
            A={}
            for v,w in edges:
                A[v]=A.get(v,0)^(1<<w)
            deg=12
            assert 2*deg**2*rank(A.values())>=len(edges)
            width_checks+=1
            break
        else:
            assert False,"ternary majority cut missing"
print(112, "exact affine/quadratic tree instances;",connectivities,"submodular cuts;",width_checks,"majority witnesses; PASS")
