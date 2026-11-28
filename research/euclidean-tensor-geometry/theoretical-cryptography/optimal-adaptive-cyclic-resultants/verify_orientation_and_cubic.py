#!/usr/bin/env python3
"""Independent exact orientation, explicit size-bound and reciprocal-fibre replay."""
from fractions import Fraction as F
from itertools import product
from math import isqrt,prod

def det(a):
    a=[r[:] for r in a]
    ans=1
    for i in range(len(a)):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None: return 0
        if i!=j:
            a[i],a[j]=a[j],a[i]; ans=-ans
        pivot=a[i][i]; ans*=pivot
        for j in range(i+1,len(a)):
            fac=a[j][i]/pivot
            for k in range(i+1,len(a)): a[j][k]-=fac*a[i][k]
            a[j][i]=0
    return ans

tested=0
for d in range(2,12):
    for t in (list(range(1,d+1)),[j*j+2 for j in range(d)],
              [2+5*j+j%3 for j in range(d)]):
        hi=[1-F(j+1,10**7) for j in range(d)]
        lo=[F(d-j,10**5) for j in range(d)]
        for z,sg in ((hi,(-1)**((d-2)*(d-3)//2)),
                     (lo,(-1)**(d-1+d*(d-1)//2))):
            assert sg*det([[1/(1-w**k) for w in z] for k in t])>0
            tested+=1
print("exact Jacobian signs at two scales",tested)

thresholds=0
for d,rho in product(range(3,13),(F(1,2),F(1,3),F(17,37),F(1,2**16))):
    a=F(2**(100*d**3))/rho**(2*d+5)
    K=(a.numerator+a.denominator-1)//a.denominator
    err=2**(30*d**3)*rho**(-2*d)*(F(1,K)+F(3840,K*K)/rho**5)
    assert err<F(1,2) and K*rho**2>=1
    thresholds+=1
print("explicit relative error majorants",thresholds)

class Quad:
    """A+B*s in Q[s]/(s^2+1/5)."""
    def __init__(self,a=0,b=0):
        self.a=F(a);self.b=F(b)
    @staticmethod
    def lift(q):
        return q if isinstance(q,Quad) else Quad(q)
    def __bool__(self): return bool(self.a or self.b)
    def __neg__(self): return Quad(-self.a,-self.b)
    def __add__(self,x):
        x=self.lift(x)
        return Quad(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __sub__(self,x): return self+-self.lift(x)
    def __rsub__(self,x): return self.lift(x)+-self
    def __mul__(self,x):
        x=self.lift(x)
        return Quad(self.a*x.a-self.b*x.b/5,self.a*x.b+self.b*x.a)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=self.lift(x)
        n=x.a*x.a+x.b*x.b/5
        return self*Quad(x.a/n,-x.b/n)
    def __rtruediv__(self,x): return self.lift(x)/self
    def __eq__(self,x):
        x=self.lift(x)
        return (self.a,self.b)==(x.a,x.b)

def norm(mod,pol):
    # Coefficient vectors are in ascending order.  Product structure is
    # multiplication on the quotient by the monic polynomial, not a formula
    # using individual roots of unity or the published cubic conditions.
    deg=len(mod)-1
    cast=Quad.lift if any(isinstance(a,Quad) for a in (*mod,*pol)) else F
    mod=list(map(cast,mod))
    def red(v):
        v=list(map(cast,v))
        for j in range(len(v)-1,deg-1,-1):
            for k in range(deg):
                v[j+k-deg]-=v[j]*mod[k]
        return (v+[cast(0)]*deg)[:deg]
    return det([red([0]*i+list(pol)) for i in range(deg)])

from math import comb
def reciprocal(P):
    n=len(P)-1
    v=[0]*(2*n+1)
    for k,z in enumerate(P):
        for i in range(k+1): v[n+k-2*i]+=comb(k,i)*z
    return v
def sample_res(p,t):
    f=reciprocal(p)
    return norm(f,[-1]+[0]*(t-1)+[1])
def discr(p):
    return -norm(p,[i*p[i] for i in range(1,len(p))])
def evalp(p,x):
    v=0
    for a in p[::-1]: v=v*x+a
    return v
for p in ([4,0,0,1],[-4,0,2,1],[4,1,1,1],[-4,1,3,1]):
    p=list(map(F,p))
    assert all(evalp(p,k)!=0 for k in (-4,-2,-1,1,2,4))
    assert discr(p)<0
r=lambda p:[sample_res(list(map(F,p)),k) for k in range(1,8)]
assert r([4,0,0,1])[:5]==[12,48,108,768,12]
assert r([-4,0,2,1])[:5]==[12,48,108,768,972]
assert r([4,1,1,1])[:6]==[18,36,162,576,288,15876]
assert r([-4,1,3,1])[:6]==[18,36,162,576,288,324]
s=Quad(0,1); p=[4*s,-1,-s,1]; q=[-4*s,-1,s,1]
po=[sample_res(p,k) for k in range(1,8)]
qo=[sample_res(q,k) for k in range(1,8)]
assert po[:6]==qo[:6]==list(map(Quad,[6,36,F(-54,5),F(-576,5),-120,F(2916,25)]))
assert po[6]-qo[6]==(-11088*s)/5
print("torsion-free cubic maximal prefixes: integer",5,"complex",6)

fibres=0
for a,s in product(range(-6,7),range(-4,5)):
    if not s: continue
    b=a+s-1; p=list(map(F,[4*s,b,a,1])); q=list(map(F,[-4*s,b,a+2*s,1]))
    if not evalp(p,2)*evalp(p,-2): continue
    pp=[sample_res(p,k) for k in range(1,7)]
    qq=[sample_res(q,k) for k in range(1,7)]
    assert pp[:4]==qq[:4]
    assert (pp[4]==qq[4])==(b==1 or b*b-b-1+5*s*s==0)
    assert (pp[5]==qq[5])==(b==-1)
    fibres+=1
print("exact cubic norm-fibre comparisons",fibres)
