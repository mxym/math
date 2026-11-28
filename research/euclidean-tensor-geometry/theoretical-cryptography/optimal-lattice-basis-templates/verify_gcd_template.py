"""An exact determinant-preserving q=12 stratum template for four parameters."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd

def choose(t,k):
    n=1
    t=int(t)
    for j in range(k):
        n*=t-j
    return n//factorial(k)

def ind_div(x,y,p,e,precision):
    a=1
    for t in (x,y):
        for j in range(e):
            a*=1-choose(t,p**j)**(p-1)
    return a**((p-1)*p**(precision-1))

def ind_val(x,y,p,e,s,precision):
    yes=ind_div(x,y,p,e,precision)
    return yes if e==s else yes-ind_div(x,y,p,e+1,precision)

def elem(kind,a):
    return (1,a,0,1) if kind==0 else (1,0,a,1)

def mat(A,B):
    a,b,c,d=A; e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

def deform(a,j):
    ans=(1,0,0,1)
    for k,v in ((0,a),(1,-Q(1,a)),(0,a),(0,-1),(1,1),(0,-1)):
        ans=mat(ans,elem(k,v*j))
    return ans

def frame(x,y,u,v):
    V=(1,0,0,1)
    for p,s,p2,s2 in ((2,2,3,1),(3,1,2,2)):
        N=3*s+1
        other=p2**(2*s2+1)
        crt=other*pow(other,-1,p**N)
        for b in range(1,s+1):
            j=crt*ind_val(x,y,p,s-b,s,N)*ind_val(u,v,p,b,s,N)
            expected=(gcd(x,y)%p**(s-b)==gcd(u,v)%p**b==0
                      and (s-b==s or gcd(x,y)%p**(s-b+1)!=0)
                      and (b==s or gcd(u,v)%p**(b+1)!=0))
            assert j%p**N==int(expected) and j%other==0
            V=mat(V,deform(p**b,j))
    a,b,c,d=V
    assert a*d-b*c==1
    return ((Q(x*a,12),Q(x*b)),(Q(y*a,12),Q(y*b)),(Q(u*c,12),Q(u*d)),(Q(v*c,12),Q(v*d)))

def success(t):
    R=frame(*t)
    if not all(x.denominator==1 for row in R for x in row):
        return False
    return gcd(*(int(a*d-b*c) for i,(a,b) in enumerate(R) for c,d in R[i+1:]))==1

# Test exact determinant normalisation at all six factorizations of 12.
count=0
for g1 in (1,2,3,4,6,12):
    g2=12//g1
    for k,l in product((-3,-1,0,1,2),(-2,1,3)):
        t=(g1,k*g1,-g2,l*g2)
        assert success(t)
        count+=1

outside=0
for t in product((-3,-2,-1,0,1,2,3),repeat=4):
    if gcd(t[0],t[1])*gcd(t[2],t[3]) in (1,2,3,4,6,9):
        assert not success(t)
        outside+=1
print("one-template target q, split patterns, successful exact panels, rejected panels:",12,6,count,outside)
