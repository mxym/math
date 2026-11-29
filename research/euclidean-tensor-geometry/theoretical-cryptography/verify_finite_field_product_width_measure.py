#!/usr/bin/env python3
"""Independent finite-rank enumeration and exact/decimal spectral checks."""
from decimal import Decimal, getcontext
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

rng=Random(0xFE1D)
def W(q,r):
    return prod((1-F(1,q**j) for j in range(1,r+1)),start=F(1))

def b(q,j,r):
    return prod((1-F(q**i,q**r) for i in range(j)),start=F(1)) if r>=j else F(0)

def transition(q,r,w,s):
    if s<0 or s>min(r,w):
        return F(0)
    return F(1,q**((r-s)*(w-s)))*W(q,r)*W(q,w)/(W(q,r-s)*W(q,w-s)*W(q,s))

def rank(q,A):
    A=[list(row) for row in A]
    if not A:
        return 0
    r=0
    for j in range(len(A[0])):
        piv=next((i for i in range(r,len(A)) if A[i][j]),None)
        if piv is not None:
            A[piv],A[r]=A[r],A[piv]
            iv=pow(A[r][j],-1,q)
            A[r]=[v*iv%q for v in A[r]]
            for i in range(r+1,len(A)):
                a=A[i][j]
                A[i]=[(v-a*u)%q for u,v in zip(A[r],A[i])]
            r+=1
    return r

def matrices(q,r,w):
    for a in product(range(q),repeat=r*w):
        yield tuple(a[j*w:(j+1)*w] for j in range(r))

def flatten(A):
    return tuple(x for row in A for x in row)

def matmul(q,A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col))%q for col in zip(*B)) for row in A)

def chain(q,n,widths):
    law=[F(int(r==n)) for r in range(n+1)]
    for w in widths:
        law=[sum(law[r]*transition(q,r,w,s) for r in range(n+1)) for s in range(n+1)]
    return law

rank_count=0
for q in (2,3):
    for u,w in product(range(4),repeat=2):
        vals=[0]*4
        for M in matrices(q,u,w):
            vals[rank(q,M)]+=1
            rank_count+=1
        assert [F(v,q**(u*w)) for v in vals]==[transition(q,u,w,s) for s in range(4)]

def product_hist(widths):
    from collections import Counter
    mats=[list(matrices(2,u,w)) for u,w in zip(widths,widths[1:])]
    hist=Counter()
    for vv in product(*mats):
        P=vv[0]
        for M in vv[1:]:
            P=matmul(2,P,M)
        hist[flatten(P)]+=1
    return {p:F(c,prod(map(len,mats))) for p,c in hist.items()}

product_count=0
for widths in ((2,1,2,2),(2,1,3,2),(2,1,2,1,2),(2,2,1,2)):
    H=product_hist(widths)
    Hr=product_hist((2,)+tuple(reversed(widths[1:-1]))+(2,))
    assert H==Hr
    by_rank=[F(0)]*3
    for M,mass in H.items():
        r=rank(2,(M[:2],M[2:]))
        by_rank[r]+=mass
    assert by_rank==chain(2,2,widths[1:])
    product_count+=len(H)

basis_count=0
for q in (2,3,4,5):
    for r,w,j in product(range(9),range(11),range(10)):
        a=sum(transition(q,r,w,s)*b(q,j,s) for s in range(min(r,w)+1))
        assert a==b(q,j,w)*b(q,j,r)
        basis_count+=1

ratios,wide_count,sort_count=0,0,0
for q in (2,3,4,5):
    for n in range(1,9):
        for x in range(n+1):
            p=[]
            for j in range(n+1):
                R=transition(q,n-x,n,n-j)/transition(q,n,n,n-j)
                test=W(q,n-x)/W(q,n)*prod(q**j-q**i for i in range(x))
                assert R==test
                p.append(R)
                ratios+=1
            assert p==sorted(p)
        for _ in range(16):
            widths=[rng.randrange(n+5) for _ in range(rng.randrange(1,7))]
            c=chain(q,n,widths+[n])
            rng.shuffle(widths)
            assert c==chain(q,n,widths+[n])
            assert sum(c)==1
            sort_count+=1
        for a in range(1,10):
            h=F(1,(q-1)*q**a)
            for x in range(n+1):
                p=[transition(q,n-x,n+a,n-y) for y in range(n+1)]+[0]
                m=h/q**x
                thin=[1-m if y==x else m if y==x+1 else 0 for y in range(n+2)]
                assert sum(abs(P-Q) for P,Q in zip(p,thin))/2 <= 4*(h*h+h/q**n)
                wide_count+=1

getcontext().prec=62
D=Decimal
cap=24
def decimal_W(q,j):
    return prod((1-D(q)**(-v) for v in range(1,j+1)),start=D(1))

def local(q,a):
    winf=decimal_W(q,130)
    arr=[decimal_W(q,j) for j in range(cap+abs(a)+1)]
    return [[D(q)**(-(y-x)*(y+a))*winf/(arr[y-x]*arr[y+a])
             if y>=max(x,-a) else D(0) for y in range(cap+1)] for x in range(cap+1)]

def propagate(row,K):
    return [sum(x*y for x,y in zip(row,col)) for col in zip(*K)]

def clock(q,x,t):
    mass=(-t).exp()
    ans=[mass*a for a in x]
    v=x
    for i in range(1,90):
        h=[D(q)**(-j) for j in range(cap+1)]
        v=[v[j]*(1-h[j])+(v[j-1]*h[j-1] if j else 0) for j in range(cap+1)]
        mass*=t/i
        ans=[a+mass*b for a,b in zip(ans,v)]
    return ans

spectral_count=0
for q in (2,3,5):
    winf=decimal_W(q,130)
    for widths,t in (([],D('0.4')),([0],D(0)),([-2,1,1,5],D('1.25')),([1,2,7],D('0.8'))):
        p=[D(1)]+[D(0)]*cap
        for a in widths:
            p=propagate(p,local(q,a))
        p=propagate(clock(q,p,t),local(q,0))
        assert abs(sum(p)-1)<D('1e-21')
        for k in range(9):
            wk=decimal_W(q,k)
            def lam(a):
                return winf/decimal_W(q,k+a) if k+a>=0 else D(0)
            z=D(q)**(-k)
            base=winf/wk**2
            actual=sum(p[j]/decimal_W(q,k-j) for j in range(k+1))/base
            exact=(-t*z).exp()*prod(lam(a) for a in widths)
            assert abs(actual-exact)<D('1e-32')
            if exact>0 and all(z*D(q)**(-a)<=D('.5') for a in widths):
                def coeff(ell):
                    m=sum(D(q)**(-a*ell)/(q-1) for a in widths)
                    if ell==1:
                        m+=t
                    return (q-1)*z**ell*m/(ell*(q**ell-1))
                series=-sum(coeff(ell) for ell in range(1,100))
                assert abs(series.exp()-exact)<D('1e-32')
            spectral_count+=1

small_count=0
for q in (2,3):
    # Compare a very small aggregate width mass directly in the finite chain.
    n=10
    A=[26,27,31]
    P=chain(q,n,[n+a for a in A]+[n])
    U=chain(q,n,[n])
    width=sum(F(1,(q-1)*q**a) for a in A)
    tv=sum(abs(a-b) for a,b in zip(P,U))/2
    assert abs(tv/width-W(q,n))<F(1,1_000)
    small_count+=1

print("PASS enumeration/product/eigen/ratios/wide/sort/spectral/small:",
      rank_count,product_count,basis_count,ratios,wide_count,sort_count,spectral_count,small_count)
