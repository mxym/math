"""Exact scalar and Krylov checks for crossing-cut spectral shrinkage."""
from fractions import Fraction as F
from math import comb,isqrt

if not __debug__:
    raise RuntimeError("run without -O")

def support_rank_jump():
    total=0
    c=F(99,101); s=F(20,101)
    assert c*c+s*s==1
    for m in [2,3,4,5,8,9,13,16,23,32,60,96]:
        beta=s/F(2*(m-1))
        assert c*c+beta*beta*(2*(m-1))**2==1
        assert 4*beta<F(1,2)
        assert c-4*beta>F(1,2)
        v=[1]+[0]*(m-1)
        for k in range(m):
            assert all(x==0 for x in v[k+1:])
            assert v[k]==1
            v=[(v[i-1] if i else 0)+(v[i+1] if i+1<m else 0) for i in range(m)]
            total+=1
    return total

def binary_sqrt(x,bits):
    u=1<<bits
    return F(isqrt((x.numerator*u*u)//x.denominator),u)
def sample(theta,N):
    A=[]
    for k in range(N+1):
        w=binary_sqrt(F(k,N),48)
        sig=max(F(0),1-theta/w) if w else F(0)
        z=(sig*(1<<34)).__floor__()
        A.append(z)
    return A

def bernstein(vals,x):
    N=len(vals)-1
    a,d=x.numerator,x.denominator
    b=d-a
    ans=sum(comb(N,k)*a**k*b**(N-k)*v for k,v in enumerate(vals))
    return F(ans,(d**N)*(1<<34))

def interp(xs,ys):
    n=len(xs)
    coeff=[]; cs=ys[:]
    for k in range(n):
        coeff.append(cs[0])
        cs=[(cs[i+1]-cs[i])/(xs[i+k+1]-xs[i])
            for i in range(len(cs)-1)]
    return coeff

def evaluate(xs,coeff,x):
    t=F(0)
    for i in range(len(coeff)-1,-1,-1):
        t=coeff[i]+(0 if i+1==len(coeff) else (x-xs[i])*t)
    return t

def majority(x,n):
    a,d=x.numerator,x.denominator; b=d-a
    if a==0 or b==0:return x
    term=b**n; acc=0
    for k in range(n+1):
        if 2*k>n:acc+=term
        top=term*(n-k)*a; low=(k+1)*b
        term,rem=divmod(top,low)
        assert rem==0
    return F(acc,d**n)

def poly_check(s,theta):
    tau=F(1,2); eps=F(1,4); N=256
    ds=sorted(set(x*x for x in s))
    assert sum(x*x for x in s)<=1 and theta>=tau
    lo=tau*tau/4;hi=tau*tau/2
    ys=[lo]+[x for x in ds if lo<x<hi]+[hi]
    a,z=max(zip(ys,ys[1:]),key=lambda p:p[1]-p[0])
    cut=(a+z)/2
    gap=(z-a)/2
    assert gap>=tau*tau/(8*(int(4/(tau*tau))+1))
    assert all(abs(x-cut)>=gap for x in ds)
    high=[x for x in ds if x>cut]
    low=[x for x in ds if x<cut]
    vals=sample(theta,N)
    y=[bernstein(vals,x) for x in high]
    coeff=interp(high,y)
    assert all(evaluate(high,coeff,x)==q for x,q in zip(high,y))
    A=max(F(1),sum(map(abs,coeff)))
    assert A<=max(1,len(high))*(2*N+1)**max(1,len(high))
    fit={x*x:max(F(0),1-theta/x) if x else F(0) for x in s}
    assert all(abs(y0-fit[x])<eps/4 for x,y0 in zip(high,y))
    n=63
    while True:
        B={x:majority((1+x-cut)/2,n) for x in ds}
        if all(B[x]<=eps/(4*A) for x in low) and all(1-B[x]<=eps/(4*A) for x in high):
            break
        n=2*n+1
        assert n<16000
    assert all(abs(evaluate(high,coeff,x)*B[x]-fit[x])<=eps for x in ds)
    return len(ds),n

def main():
    q=F(1,1<<18)
    cases=[
        ((F(4,5),F(51,100),F(18,100),F(12,100),F(8,100)),F(1,2)),
        ((F(1,2)-q,F(1,2),F(1,2)+q,F(19,100),F(1,10),F(3,100)),F(1,2)),
        ((F(61,100),F(56,100),F(2,5),F(22,100),F(3,50)),F(3,5)),
        ((F(68,100),F(49,100),F(39,100),F(26,100),F(11,100),F(1,100)),F(1,2)),
    ]
    out=[poly_check(v,t) for v,t in cases]
    assert sum(a for a,b in out)==22
    print("PASS",support_rank_jump(),"Krylov pivots;",
          out,"finite spectra / filter degrees")
if __name__=="__main__":
    main()
