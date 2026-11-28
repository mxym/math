"""Finite exact tests for the order-gap and primary projection statements."""
from itertools import product, combinations
from math import gcd,prod
from random import Random
import sympy as S
from fractions import Fraction as R

def order(q,x):
    return q//gcd(q,x)

def masks(p,e):
    for b in range(1<<(e)):
        yield {k for k in range(e+1) if k==0 or b>>(k-1)&1}

def support(p,e,levels,x):
    x%=p**e
    if x==0:return True
    while x%p==0:
        x//=p;e-=1
    return e in levels

def test_variable(F,p,t,x):
    return all(F(x-j*t)for j in range(p)) and all(F(x-j*t+p*t)for j in range(2,p))

lifts=clauses=phase=rational=0
for p,e in ((2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(5,2),(5,3)):
    for lev in masks(p,e):
        for r in range(1,e):
            if r in lev or r+1 not in lev:
                continue
            Q=p**(r+1)
            F=lambda x:support(p,r+1,lev,x)
            assert F(0)
            for x in range(Q):
                if x%p:assert F(x)
                if x%p==0 and x%(p*p):assert not F(x)
                vals=F(x) and F(p*x)
                if vals:assert x%(p*p)==0
                phase+=1
            for t in range(Q):
                assert ((t*(Q//p))%Q!=0)==(t%p!=0)
                if not t%p:continue
                for x in range(Q):
                    if test_variable(F,p,t,x):
                        assert x%(p*p) in (0,t%(p*p))
                    if x in (0,t):
                        assert test_variable(F,p,t,x)
                    lifts+=1
                for bs in product((0,1),repeat=3):
                    v=(sum(bs)-1)*t
                    assert (F(v) and F(p*v))==(sum(bs)==1)
                    clauses+=1

def Fpoly(w,z):
    q=len(w)
    j=S.Symbol("j")
    P=[0]*q
    for a,c in enumerate(w):
        P[(a*z)%q]+=c
    return S.rem(S.Poly.from_list(P[::-1],j),S.Poly(S.cyclotomic_poly(q,j),j))

for p,e in ((2,2),(2,3),(2,4),(3,2),(3,3)):
    q=p**e
    def ram(k,x):
        if x%p**k==0:return p**(k-1)*(p-1)
        if x%p**(k-1)==0:return -p**(k-1)
        return 0
    for lev in masks(p,e):
        w=[2*q+sum(ram(k,i)for k in lev if k)for i in range(q)]
        assert min(w)>0 and sum(w)==2*q*q
        for t in range(q):
            assert (not Fpoly(w,t).is_zero)==support(p,e,lev,t)
            rational+=1

cases=0
for p,e,lev in ((2,2,{0,2}),(2,3,{0,1,3}),(3,2,{0,2})):
    q=p**e
    A=lambda x:support(p,e,lev,x)
    for C in (((0,1,2),),tuple(combinations(range(4),3))):
        sat=any(all(sum(z[i]for i in L)==1 for L in C)
                for z in product((0,1),repeat=4))
        poss=False
        for t in (a for a in range(q) if a%p):
            xs=[x for x in range(q)if test_variable(A,p,t,x)]
            for z in product(xs,repeat=4):
                if all(A(sum(z[i]for i in L)-t) and A(p*(sum(z[i]for i in L)-t))
                        for L in C):
                    poss=True
        assert poss==sat
        cases+=1

def divs(q):
    return [i for i in range(1,q+1) if q%i==0]

def prim(q,p):
    m=1
    while q%p==0:q//=p;m*=p
    return m

def op(q,u,v):
    return sum(a*b for a,b in zip(u,v))%q

rng=Random(12820)
crt=0
for q in (6,10,12,15,18):
    fs=[p for p in divs(q)if S.isprime(p)]
    modules=[prim(q,p) for p in fs]
    ee=[(q//m)*pow(q//m,-1,m)%q for m in modules]
    universe=list(product(range(q),repeat=2))
    for z in range(18):
        N=[]
        for _ in range(4):
            caps=[rng.choice(divs(a))for a in modules]
            D={d for d in divs(q) if any(cap%d==0 for cap in caps)}
            D|={d for d in divs(q)
                  if all(cap%gcd(d,pp)==0 for cap,pp in zip(caps,modules))
                  and rng.randrange(2)}
            a=tuple(rng.randrange(q)for _ in range(2))
            N.append((a,D))
        P={x for x in universe if all(order(q,op(q,a,x)) in D for a,D in N)}
        Proj={tuple(z*F%q for z in x)for x in P for F in ee}
        assert Proj<=P
        for h in universe:
            assert all(op(q,x,h)==0 for x in P)==all(op(q,x,h)==0 for x in Proj)
            crt+=1


mixed=0
for p,a,b in ((3,1,1),(3,2,1),(3,2,2),(5,2,2)):
    P,B=p**a,2**b
    d=P*B
    smaller=[j for j in divs(d) if j>1 and j%P]
    for r0 in range(8):
        allowed={1,d}|{x for x in smaller if rng.randrange(2)}
        F=lambda x,y: order(P,x)*order(B,y) in allowed
        for t in (j for j in range(P)if j%p):
            for u in (j for j in range(B)if j%2):
                for y,z in product(range(P),range(B)):
                    good=F(y,z) and F(y-t,z-u)
                    if good:assert (y-(z%2)*t)%p==0
                    if (y,z) in ((0,0),(t,u)):assert good
                    mixed+=1
                for xs in product((0,1),repeat=3):
                    assert F((sum(xs)-1)*t,0)==(sum(xs)==1)
    for z in range(B):
        assert F(1,z)==(z%2==1)

color=0
for pp,rr,ss in ((2,3,5),(9,25,1),(4,9,5)):
    d=pp*rr*ss
    # Among these divisors only d itself has full pp-order.
    allowed={d}|{x for x in divs(d) if x%pp}
    for f in range(rr):
        assert (pp*order(rr,f)*ss in allowed)==(gcd(f,rr)==1)
        color+=1

both=0
nands=0
for fs in ((2,3),(3,5),(2,3,5)):
    d=prod(fs)
    for t in product(*(range(p)for p in fs)):
        A=[R(1),R(1)]
        for bits in product((0,1),repeat=len(fs)):
            o=prod(p for p,x,b in zip(fs,t,bits)if x and b)
            value={1:R(1),d:R(0)}.get(o,R(o,2*d*d))
            A[sum(bits)%2]*=value
        assert (A[0]!=A[1])==all(t)
        both+=1
    p,r=fs[:2]
    for t,u in product(range(1,p),range(1,r)):
        for x,y in product(range(p),range(r)):
            F=lambda a,b: a%p==0 or b%r==0
            assert (F(x,y-u) and F(x-t,y))==((x==0 and y==0)or(x==t and y==u))
            nands+=1

print("PASS lifted variables, clauses, phase layers, exact rational spectra, complete cases and primary probes:",
      lifts,clauses,phase,rational,cases,crt,mixed,color,both,nands)
