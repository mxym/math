#!/usr/bin/env python3
"""Exact finite checks for signed radix slots and two arithmetic examples."""
from itertools import product
from math import gcd,isqrt
import sympy as sp

def con(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            out[i+j]+=u*v
    return out

def ev(a,b):
    t=0
    for x in reversed(a):t=t*b+x
    return t

def trim(a):
    while a and not a[-1]: a.pop()
    return a

def dec(n,b,slots):
    a=[]
    while n or any(j>=len(a) for j in slots):
        w=slots.get(len(a),1)
        m=b**w
        r=(n+m//2)%m-m//2
        n=(n-r)//m
        a+=[r]+[0]*(w-1)
    return trim(a)

def isprime(n):
    return n>1 and all(n%i for i in range(2,isqrt(n)+1))

tests=0
for b in range(3,10):
    R=list(range(-(b//2), (b+1)//2))
    for a in product(R,repeat=3):
        assert dec(ev(a,b),b,{})==trim(list(a))
        tests+=1
maskchecks=0
for b in range(3,12):
    for i,j,k in product((-1,0,1),repeat=3):
        a=[i*(b*b//2-1),0,j,k*(b**3//2-1),0,0,-1]
        assert dec(ev(a,b),b,{0:2,3:3})==trim(a[:])
        maskchecks+=1
print(f"Balanced ordinary roundtrips={tests}; mixed-width roundtrips={maskchecks}")

z=sp.Symbol("z")
def P(a):
    return sp.Poly(sum(v*z**i for i,v in enumerate(a)),z,domain=sp.ZZ)
def calc(f,g,wide):
    b=101
    u,v=ev(f,b),ev(g,b)
    N=u*v
    assert gcd(N,b-1)==1 and isprime(u) and isprime(v)
    C=con(f,g)
    D=[1,-2,1]
    W=con(C,D)
    T1=[f[0]]+[0]*(len(f)-1)+[-f[-1]]
    T2=[g[0]]+[0]*(len(g)-1)+[-g[-1]]
    H=con(T1,T2)
    M=(b-1)**2*N
    assert ev(W,b)==M and max(map(abs,W))*2>b
    if wide:
        decoded=dec(M,b,wide)
    else:
        decoded=dec(M-ev(H,b),b,{})
        decoded=decoded+[0]*(len(H)-len(decoded))
        decoded=[a+b for a,b in zip(decoded,H)]
    assert decoded==W
    C0=P(decoded).exquo(P(D))
    assert C0==P(C)
    content,ff=sp.factor_list(C0)
    assert content==1
    gs={gcd(N,abs(int(A.eval(b)))) for A,d in ff}
    assert {u,v}<=gs
    print(f"Synthetic fixture: N={N}; factor gcds={sorted(gs-{1})}; raw height={max(C)}; filtered height={max(map(abs,W))}; wide slots={sorted(wide)}")

calc([9,9,10,9],[7,8,9,9],{})
calc([4,4,5,5,5],[10,10,11,11,11],{0:2,5:2,10:2})
