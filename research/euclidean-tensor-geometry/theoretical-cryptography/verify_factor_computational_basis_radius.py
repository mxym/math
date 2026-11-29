"""Exact finite checks for the pointwise computational-basis radius."""
from fractions import Fraction as F
from math import lcm
from functools import lru_cache
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

R0=(F(0),F(0))
C0=(R0,R0)
def rr(a): return F(a),F(0)
def radd(a,b): return a[0]+b[0],a[1]+b[1]
def rsc(a,c): return a[0]*c,a[1]*c
def rneg(a): return -a[0],-a[1]
def rsub(a,b): return radd(a,rneg(b))
def rmul(a,b):
    return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def rsign(v):
    a,b=v
    if a==0:return (b>0)-(b<0)
    if b==0 or (a>0)==(b>0):return (a>0)-(a<0)
    u=a*a-2*b*b
    assert u!=0
    return ((a>0)-(a<0))*((u>0)-(u<0))
def cadd(a,b): return radd(a[0],b[0]),radd(a[1],b[1])
def csc(a,c): return rsc(a[0],c),rsc(a[1],c)
def cconj(a): return a[0],rneg(a[1])
def cmul(a,b):
    x,y=a;u,v=b
    return rsub(rmul(x,u),rmul(y,v)),radd(rmul(x,v),rmul(y,u))
def cabs(a):return radd(rmul(a[0],a[0]),rmul(a[1],a[1]))
def csum(seq):
    x=C0
    for z in seq:x=cadd(x,z)
    return x
def ip(a,b):
    return csum(cmul(cconj(u),v) for u,v in zip(a,b) if u!=C0 and v!=C0)
def phaseval(t,v):
    return ((v,R0),(R0,v),(rneg(v),R0),(R0,rneg(v)))[t%4]


def endpoint():
    # e^(i*pi/4)=(1+i)/sqrt(2). Multiplying c and s by the same
    # e^(i*pi/8) puts both required amplitudes in Q(i,sqrt(2)).
    half=F(1,2); h=(F(0),half)
    root=(h,h); one=(rr(1),R0)
    ca=csc(cadd(one,root),half)
    sa=csc(cmul((R0,rr(1)),cadd(one,csc(root,-1))),half)
    assert cabs(ca)==(half,F(1,4))
    assert cabs(sa)==(half,F(-1,4))
    assert cabs(ca)[0]+cabs(sa)[0]==1
    count=0
    for m in (0,1,2,3,7,17):
        for n in (1,2,5,9):
            u=(rr(F(m*m-1,m*m+1)),rr(F(2*m,m*m+1)))
            v=(rr(F(n*n-1,n*n+1)),rr(F(2*n,n*n+1)))
            a=[cmul(ca,u),cmul(sa,v)]
            b=[cmul(sa,u),cmul(ca,v)]
            wa=[cmul(sa,u),csc(cmul(ca,v),-1)]
            wb=[csc(cmul(ca,u),-1),cmul(sa,v)]
            # The fixed source U_t contributes the 1/sqrt(2) factor
            # to these orthogonal test vectors.
            assert ip(wa,a)==C0 and ip(wb,b)==C0
            assert rsc(cabs(ip(wa,b)),half)==rr(F(1,4))
            assert rsc(cabs(ip(wb,a)),half)==rr(F(1,4))
            assert cabs(ip(a,b))==rr(F(1,2))
            count+=2
    return count

Z=(0,0)
O=(1,0)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def n2(a):return a[0]**2+a[1]**2
def gsum(xs):
    z=Z
    for x in xs:z=add(z,x)
    return z
def eye(n):return [[O if i==j else Z for j in range(n)] for i in range(n)]
def dg(A):return [[conj(x) for x in r] for r in zip(*A)]
def mm(A,B):
    return [[gsum(mul(x,y) for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def mlin(*xs):
    A=xs[0][0]
    return [[gsum(mul(k,B[i][j]) for B,k in xs) for j in range(len(A[0]))]
            for i in range(len(A))]
def rot(A,c,s):
    return mlin((eye(len(A)),O),(mm(A,A),(c-1,0)),(A,(0,s)))
def scaled(A):
    den=lcm(*(x.denominator for r in A for z in r for x in z))
    return [[tuple(int(x*den) for x in z) for z in r] for r in A],den

def basis_probe(m,c,s,delta,H):
    cc=F(m*m-1,m*m+1); ss=F(2*m,m*m+1)
    p=s*s; z=2*p-1; w=2*c*s
    V=[[O,Z,Z],[Z,(0,z),(0,w)],[Z,(0,w),(0,-z)]]
    A=[[Z,O,Z],[O,Z,Z],[Z,Z,Z]]
    B=mm(V,mm(A,dg(V)))
    assert mm(V,dg(V))==eye(3)
    assert B==[[Z,(0,-z),(0,-w)],[(0,z),Z,Z],[(0,w),Z,Z]]
    bracket=mlin((mm(A,B),O),(mm(B,A),(-1,0)))
    assert [v[0] for v in bracket]==[(0,2*z),Z,Z]
    R,T=rot(A,cc,ss),rot(A,cc,-ss)
    assert mm(R,T)==eye(3)
    G=[dg(V),T,V,T,dg(V),R,V,R]
    seq=[scaled(g) for g in G]
    L=int(H*m*m/4)
    v=[O,Z,Z];d=1; count=0
    for _ in range(L):
        for C,M in seq:
            v=[gsum(mul(x,y) for x,y in zip(r,v)) for r in C]
            d*=M
            assert sum(map(n2,v))==d*d
            assert m*m*(n2(v[1])+n2(v[2]))<=64*d*d
            fd=4*d*d; nn=n2(add((d,0),v[0]))
            assert (fd-nn)*delta.denominator**2<=fd*delta.numerator**2
            count+=1
    y=F(v[0][1],d)
    a=(1-y)/2
    if p>=F(2,3):
        assert a>=F(2,3)
    if p<=F(1,3):
        assert a<=F(1,3)
    correct=1 if p>=F(2,3) else 0
    plus=add((d,0),v[0])
    minus=add(v[0],(-d,0))
    out=add(plus,mul((0,1 if correct else -1),minus))
    fd=8*d*d
    assert (fd-n2(out))*delta.denominator**2<=fd*delta.numerator**2
    return count,int(p>=F(2,3) or p<=F(1,3))


def main():
    total=prom=0
    d=F(2,5); H=F(393,1000)
    for m in (43,57,72):
        for c,s in ((F(39999,40001),F(400,40001)),(F(400,40001),F(39999,40001))):
            a,b=basis_probe(m,c,s,d,H)
            total+=a;prom+=b
    assert prom==6
    print("PASS",endpoint(),"exact unambiguous tests;",total,
          "known-basis checkpoints;",prom,"final standard-gap basis cases")
if __name__=="__main__":
    main()
