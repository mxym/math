
"""Exact physical single-bit bias from a certified quadratic readout involution."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
import sys

import numpy as np


def toggle(P,x):
    if x in P:P.remove(x)
    else:P.add(x)


def degree(P):return max((g.bit_count() for g in P),default=0)


def indices(u):
    while u:
        x=u&-u;yield x.bit_length()-1;u^=x


def shifted(P,a):
    T=set()
    for g in P:
        h=g&a;u=h
        while True:
            toggle(T,g^u)
            if not u:break
            u=(u-1)&h
    return T


def product(P,Q,cap):
    if len(P)*len(Q)>cap:raise ValueError('ANF work cap')
    S=set()
    for a in P:
        for b in Q:toggle(S,a|b)
    return S


def subst(P,t,g,cap):
    S=set(P)
    for p in P:
        if p&t:toggle(S,(p^t)|g)
    if len(S)>cap:raise ValueError('ANF support cap')
    return S


def readout_toggle(n,gates,t,cap=4096):
    D=[set() for j in range(n)];D[t]={0};peak=1;deg=0
    # Conjugate the designated output toggle, not an entire circuit.
    for w,C in reversed(gates):
        assert w not in C
        a=1<<w;p=sum(1<<j for j in C)
        U=[subst(u,a,p,cap) for u in D]
        Q={0}
        for j in C:Q=product(Q,U[j]^{1<<j},cap)
        U[w]^=Q^{p}
        if len(U[w])>cap:raise ValueError('ANF support cap')
        peak=max(peak,max(map(len,U)));deg=max(deg,max(map(degree,U)))
        D=U
    return D,peak,deg


def phase_rank(D):
    n=len(D);c=sum((0 in p)<<j for j,p in enumerate(D))
    keys=sorted({x for p in D for x in p if x});addr={u:j for j,u in enumerate(keys)}
    W={};basis=[];shifts=[]
    for j,p in enumerate(D):
        a=sum(1<<addr[u] for u in p if u)
        x=0
        while a:
            y=a.bit_length()-1
            if y not in W:
                b=len(basis);W[y]=(a,b);basis.append({keys[k] for k in indices(a)});shifts.append(0)
                x^=1<<b;break
            b,i=W[y];a^=b;x^=1<<i
        for j0 in indices(x):shifts[j0]|=1<<j
    return c,basis,shifts


def gauss(T,n):
    T=set(T);m=0
    assert degree(T)<=2
    while True:
        q=next((j for j in T if j.bit_count()==2),None)
        if q is None:break
        u=q&-q;v=q^u
        A=[];B=[];W=set()
        for j in T:
            if j==q:continue
            if j&u:A.append(j^u)
            elif j&v:B.append(j^v)
            else:W.add(j)
        for a in A:
            for b in B:toggle(W,a|b)
        T=W;m+=1
    if any(T):return 0
    return (-1 if 0 in T else 1)*(1<<(n-m))


def solve(n,Fcube,gates,t,r_cap=8):
    assert degree(Fcube)<=3
    D,peak,d=readout_toggle(n,gates,t)
    base,Q,W=phase_rank(D);r=len(Q)
    if r>r_cap or any(degree(q)>2 for q in Q):raise ValueError('readout rank/degree cap')
    us=[base];zs=[set()]
    for h,g in zip(W,Q):
        us.extend([s^h for s in us]);zs.extend([s^g for s in zs])
    b=0
    for m,a in enumerate(us):
        P=Fcube^shifted(Fcube,a)
        for v,R in enumerate(zs):
            b+=(-1)**(m&v).bit_count()*gauss(P^R,n)
    return F(b,1<<(n+r)),D,(r,peak,d,(1<<r)**2)


def example(n,count,seed):
    R=Random(seed);P=[]
    t,z1,z2,z3,z4,s=range(6)
    for y in range(6,n):
        a,b=((z1,z2) if y%2==0 else (z3,z4))
        # Four ordinary Toffolis implement y <- y+t*a*b
        # with a dirty scratch s, which is restored.
        P.extend(((s,(a,b)),(y,(t,s)),(s,(a,b)),(y,(t,s))))
    for j in range(count):
        u,v=R.sample(range(1,n),2)
        g=R.choice([w for w in range(n) if w not in (u,v)])
        P.append((g,(u,v)))
    F0={1|(1<<z1)|(1<<z2),1|(1<<z3)|(1<<z4)}
    while len(F0)<min(1650,(n-1)*(n-2)*(n-3)//6):
        F0.add(sum(1<<i for i in R.sample(range(1,n),3)))
    return F0,P,t


def exact_array(n,phase,gates,t,D):
    X=np.arange(1<<n,dtype=np.int64);Y=X.copy()
    for h,s in gates:
        m=sum(1<<w for w in s)
        Y[(Y&m)==m]^=1<<h
    Z=np.empty_like(Y);Z[Y]=X
    Q=Z[Y^(1<<t)];C=X.copy()
    for i,P in enumerate(D):
        for g in P:C[(X&g)==g]^=1<<i
    assert np.array_equal(C,Q)
    R=np.ones(len(X),dtype=np.int64)
    for g in phase:R[(X&g)==g]*=-1
    return F(int(R@R[Q]),len(X))


def verify():
    for i in range(30):
        n=10+(i%3);P,G,t=example(n,13+i,7195+i)
        out,D,C=solve(n,P,G,t)
        assert C[0]==2 and out==exact_array(n,P,G,t,D)
    n=96;P,G,t=example(n,400,422652)
    v,D,C=solve(n,P,G,t)
    assert C[0]==2 and abs(v)>F(1,20) and abs(v)<=1
    print('Large one-bit result: n/gates/cubics',n,len(G),len(P),
          'rank / peak row / peak degree / Gauss calls',C,flush=True)
    print('Exact physical bias:',v,'approx',float(v))
    return 30


if __name__=='__main__':
    if not __debug__ or sys.argv[1:]:raise RuntimeError('No flags.')
    print('Small exact all-label/bias validations:',verify())
