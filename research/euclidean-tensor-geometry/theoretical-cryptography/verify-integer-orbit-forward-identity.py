"""Bounded exact check of integer orbit certificates and declared probability laws."""
from collections import deque
from itertools import product
from math import prod
from random import Random
from sympy import Matrix, Poly, cyclotomic_poly
from sympy.matrices.normalforms import hermite_normal_form

rng = Random(630116)

def permute(x, g):
    y = [0]*len(x)
    for i,j in enumerate(g):
        y[j] = x[i]
    return tuple(y)

def hnf(rows):
    return hermite_normal_form(Matrix(rows).T)

def orbit(u,G):
    S = {u}
    q = deque([u])
    while q:
        x = q.popleft()
        for i,g in enumerate(G):
            y = permute(x,g)
            if y not in S:
                S.add(y); q.append(y)
    return S

def small(u,G):
    S = [u]
    words = [()]
    H = hnf(S)
    cursor = 0
    while cursor < len(S):
        x = S[cursor]
        for i,g in enumerate(G):
            y = permute(x,g)
            Hy = hnf(S+[y])
            if Hy != H:
                S.append(y); words.append(words[cursor]+(i,)); H=Hy
        cursor+=1
    for x,w in zip(S,words):
        y=u
        for i in w:
            y=permute(y,G[i])
        assert x==y
    return S,H

arbs=points=0
for b in range(3,11):
    for z in range(8):
        u=tuple(rng.randrange(2) for j in range(b))
        G=[tuple(rng.sample(range(b), b)) for _ in range(1+z%3)]
        S=orbit(u,G)
        T,L=small(u,G)
        assert set(T)<=S and hnf(sorted(S))==L
        arbs+=1; points+=len(S)
        for obj_m in (2,3,4,6,9):
            a=tuple(rng.randrange(obj_m) for j in range(b))
            def check(x):
                return sum(u*w for u,w in zip(x,a))%obj_m==0
            assert all(map(check,S))==all(map(check,T))

def onehot(x,q):
    return tuple(int(k==v) for v in x for k in range(q))

seed = [onehot(x,2) for x in ((0,0,0),(1,1,0),(1,0,1),(0,1,1))]
extra = onehot((1,0,0),2)
assert Matrix(seed).rank()==Matrix(seed+[extra]).rank()
assert hnf(seed)!=hnf(seed+[extra])
assert not any(sum(u[1::2])%2 for u in seed) and sum(extra[1::2])%2==1

def remainder(v,mod):
    r=len(mod)-1
    v=list(v)+[0]*r
    for i in range(len(v)-1,r-1,-1):
        if v[i]:
            for j,m in enumerate(mod[:-1]):
                v[i-r+j]-=v[i]*m
    return tuple(v[:r])

def mul(x,y,mod):
    s=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            s[i+j]+=a*b
    return remainder(s,mod)

def hats(tab,k,mod):
    q=len(tab)
    a=[0]*q
    for i,w in enumerate(tab):
        a[i*k%q]+=w
    return remainder(a,mod)

def rho(ms, a, j):
    return tuple(x*j%m for x,m in zip(a,ms))

def plus(ms, a, b):
    return tuple((x+y)%m for x,y,m in zip(a,b,ms))

def getlaw(ms,terms):
    u={(0,)*len(ms): 1}
    D=1
    for a,tab in terms:
        z={}
        for x,p in u.items():
            for j,w in enumerate(tab):
                if w:
                    y=plus(ms,x,rho(ms,a,j))
                    z[y]=z.get(y,0)+p*w
        u=z
        D*=sum(tab)
    return u,D

def test_ratio(ms,lhs,rhs,q,mod):
    terms=lhs+rhs
    G=[]
    for i,m in enumerate(ms):
        G.append(tuple(j*q+(k+a[i]*(q//m))%q
                       for j,(a,_) in enumerate(terms) for k in range(q)))
    B,H=small(onehot((0,)*len(terms),q),G)
    N,M=(prod(sum(u) for _,u in L) for L in (lhs,rhs))
    def accept(x):
        xx=[x[i*q:(i+1)*q].index(1) for i in range(len(terms))]
        a,b=remainder([M],mod),remainder([N],mod)
        for i,(_,t) in enumerate(terms):
            z=hats(t,xx[i],mod)
            assert any(z)
            if i<len(lhs):
                a=mul(a,z,mod)
            else:
                b=mul(b,z,mod)
        return a==b
    a,b=getlaw(ms,lhs),getlaw(ms,rhs)
    exact=all(a[0].get(x,0)*b[1]==b[0].get(x,0)*a[1]
              for x in a[0].keys()|b[0].keys())
    assert exact==all(map(accept,B))
    return len(B)

law_rows=law_checks=0
for q in (2,3,4,6,8,9,10,12,15):
    mod=tuple(reversed(Poly(cyclotomic_poly(q)).all_coeffs()))
    m=next((k for k in range(2,q) if q%k==0), q)
    ms=(q,m)
    for n in range(6):
        a=tuple(rng.randrange(z) for z in ms)
        b=tuple(rng.randrange(z) for z in ms)
        tabs=[]
        for _ in range(3):
            w=[rng.randrange(1,7) for j in range(q)]
            w[0]=sum(w[1:])+1   # Dominant origin: no Fourier zeros.
            tabs.append(tuple(w))
        t=tuple(sum(tabs[0][i]*tabs[1][(j-i)%q] for i in range(q)) for j in range(q))
        lhs=[(a,tabs[0]),(a,tabs[1]),(b,tabs[2])]
        rhs=[(a,t),(b,tabs[2] if n%2==0 else tabs[2][1:]+tabs[2][:1])]
        law_rows+=test_ratio(ms,lhs,rhs,q,mod)
        law_checks+=1

print("PASS general permutation orbits and rows, rational span negative control, forward laws and witnesses:",
      arbs,points,1,law_checks,law_rows)
