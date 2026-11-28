#!/usr/bin/env python3
"""Artificial marked-shell and vector-theta checks; requires mpmath."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import mpmath as mp

mp.mp.dps=62

def shells(q,c,forms,labels,D,L,box):
    T=[defaultdict(int) for j in range(q)]
    for x in product(range(-box,box+1),repeat=len(c)):
        v=tuple(F(i)+a for i,a in zip(x,c))
        val=D*forms(v)
        assert val.denominator==1 and val>=0
        e=int(val)
        if e<=L: T[labels(x)%q][e]+=1
    S=defaultdict(int)
    for row in T:
        for e,k in row.items(): S[e]+=k
    return T,S

def conv(a,b,L):
    n=defaultdict(int)
    for i,x in a.items():
        for j,y in b.items():
            if i+j<=L: n[i+j]+=x*y
    return dict(n)

def shell_checks():
    n=0
    L=36
    for q in (2,3,4,5,6,10,12):
        A,T=shells(q,(F(0),),lambda z:2*z[0]**2,lambda x:x[0],1,L,12)
        B,U=shells(q,(F(0),F(0)),lambda z:2*(z[0]+z[1])**2+3*z[1]**2,
                   lambda x:x[0]+x[1],1,L,15)
        C,V=shells(q,(F(0),),lambda z:3*z[0]**2,lambda x:x[0],1,L,12)
        for j in range(q):
            assert conv(A[j],U,L)==conv(B[j],T,L)
            n+=1
        u,v=conv(A[1],V,L),conv(C[1],T,L)
        assert min(k for k in u.keys()|v.keys() if u.get(k,0)!=v.get(k,0))==2
    for a,b in ((1,3),(2,5),(4,9)):
        A,T=shells(2,(F(1,2),),lambda z:a*z[0]**2,lambda x:x[0],4,L,10)
        B,U=shells(2,(F(3,2),),lambda z:b*z[0]**2,lambda x:x[0],4,L,10)
        assert A[0]==A[1] and B[0]==B[1]
        for j in range(2):
            assert conv(A[j],U,L)==conv(B[j],T,L)
            n+=1
    return n

def B(a,b):
    return 2*a[0]*b[0]+a[0]*b[1]+a[1]*b[0]+2*a[1]*b[1]

def transform_checks():
    # Rank 2 with Gram [[2,1],[1,2]], discriminant order 3 and level 3.
    classes=[(F(0),F(0)),(F(2,3),F(-1,3)),(F(1,3),F(1,3))]
    def cv(x): return mp.mpf(x.numerator)/x.denominator
    def E(x): return mp.exp(2*mp.pi*1j*x)
    for a in classes:
        assert (3*B(a,a)/2).denominator==1
        assert all(B(a,v).denominator==1 for v in ((F(1),F(0)),(F(0),F(1))))
    def theta(c,tau):
        return mp.fsum(E(tau*cv(B(z,z)/2)) for z in (
                       (c[0]+i,c[1]+j) for i,j in product(range(-14,15),repeat=2)))
    n=0
    for tau in (mp.mpc(".21",".79"),mp.mpc("-.16","1.26"),mp.mpc(".31","1.07")):
        for a in classes:
            s=mp.fsum(E(cv(B(a,b)))*theta(b,tau) for b in classes)
            assert abs(theta(a,-1/tau)-(tau/1j)/mp.sqrt(3)*s)<mp.mpf("1e-58")
            assert abs(theta(a,tau+1)-E(cv(B(a,a)/2))*theta(a,tau))<mp.mpf("1e-58")
            n+=2
    return n

if __name__=="__main__":
    print("PASS",shell_checks(),"exact marked-shell rows;",transform_checks(),"coset theta transforms")
