#!/usr/bin/env python3
"""Exact small checks of the one-sided product-localization estimator."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")

class Q:
    __slots__=('r','i')
    def __init__(self,r=0,i=0):
        self.r,self.i=F(r),F(i)
    def __add__(self,other):
        z=other if isinstance(other,Q) else Q(other)
        return Q(self.r+z.r,self.i+z.i)
    __radd__=__add__
    def __neg__(self):
        return Q(-self.r,-self.i)
    def __sub__(self,other):
        z=other if isinstance(other,Q) else Q(other)
        return self+-z
    def __rsub__(self,other):
        return -self+other
    def __mul__(self,other):
        z=other if isinstance(other,Q) else Q(other)
        return Q(self.r*z.r-self.i*z.i,self.r*z.i+self.i*z.r)
    __rmul__=__mul__
    def __truediv__(self,other):
        return Q(self.r/other,self.i/other)
    def star(self):
        return Q(self.r,-self.i)
    def __eq__(self,other):
        z=other if isinstance(other,Q) else Q(other)
        return self.r==z.r and self.i==z.i
    def __bool__(self):
        return bool(self.r or self.i)
    def __repr__(self):
        return f'Q({self.r},{self.i})'

def eye(n):
    return [[Q(i==j) for j in range(n)] for i in range(n)]
def zero(n):
    return [[Q(0)]*n for _ in range(n)]
def star(A):
    return [[x.star() for x in col] for col in zip(*A)]
def trace(A):
    return sum(A[i][i] for i in range(len(A)))
def add(A,B,s=1,t=1):
    return [[x*s+y*t for x,y in zip(a,b)] for a,b in zip(A,B)]
def mm(A,B):
    n=len(A)
    C=zero(n)
    for i in range(n):
        for j,u in enumerate(A[i]):
            if u:
                for k,v in enumerate(B[j]):
                    if v:
                        C[i][k]+=u*v
    return C
def ten(A,B):
    return [[x*y for x in a for y in b] for a in A for b in B]
def kron(As):
    A=[[Q(1)]]
    for B in As:
        A=ten(A,B)
    return A

I=eye(2)
X=[[Q(0),Q(1)],[Q(1),Q(0)]]
Y=[[Q(0),Q(0,-1)],[Q(0,1),Q(0)]]
Z=[[Q(1),Q(0)],[Q(0),Q(-1)]]
axes=[I]+[add(I,P,F(1,2),F(1,2)) for P in (X,Y,Z)]
modes=axes+[add(I,P,F(1,2),F(-1,2)) for P in (X,Y,Z)]

def decomp(T):
    cs=[trace(mm(P,T)) for P in (X,Y,Z)]
    return list(zip([(trace(T)-sum(cs))/2]+cs,axes))

rng=Random(772772)
for _ in range(40):
    T=[[Q(F(rng.randrange(-3,4),7),F(rng.randrange(-3,4),7))
        for _ in range(2)] for _ in range(2)]
    result=zero(2)
    for c,P in decomp(T):
        result=add(result,P,1,c)
    assert result==T

N=3
D=2**N
# Two disjoint generalized reflections per layer, with a local rotation layer.
gatesA=[{0:modes[2],1:modes[6]},{2:modes[1]}]
gatesB=[{0:modes[5],2:modes[3]},{1:modes[4]}]
rot=[[Q(F(3,5)),Q(0,F(4,5))],[Q(0,F(4,5)),Q(F(3,5))]]
local=[rot,star(rot),rot]
def reflection(g):
    return add(eye(D),kron([g.get(i,I) for i in range(N)]),1,-2)
def layer(gs):
    ans=eye(D)
    for g in gs:
        ans=mm(reflection(g),ans)
    return ans
U_prev=mm(kron(local),layer(gatesA))
U=mm(layer(gatesB),U_prev)

def expand(gates,proj):
    terms=[(Q(1),list(proj))]
    for g in gates:
        idx=[i for i in sorted(g) if proj[i]!=I]
        if not idx:
            continue
        new=[]
        for val,sites in terms:
            for l,r in product((0,1),repeat=2):
                facs=sites.copy()
                for i,Pi in g.items():
                    facs[i]=mm(mm(Pi if l else I,facs[i]),Pi if r else I)
                for ch in product(*(decomp(facs[i]) for i in idx)):
                    weight=val*((-2)**(l+r))
                    factors=facs.copy()
                    for i,(v,P) in zip(idx,ch):
                        weight*=v
                        factors[i]=P
                    if weight:
                        new.append((weight,factors))
        terms=new
    return terms

def expval(A,rho):
    return trace(mm(A,rho))

def poly_add(a,b,s=1,t=1):
    return [(s*a[j] if j<len(a) else 0)+(t*b[j] if j<len(b) else 0)
            for j in range(max(len(a),len(b)))]
def poly_mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            c[i+j]+=u*v
    return c
def poly_eval(f,z):
    x=F(0)
    for c in reversed(f):
        x=x*z+c
    return x
def poly_filter(a,R):
    fs=[F(1)]
    for i in range(1,a+1):
        fs=poly_mul(fs,[F(1),F(-1,i)])
    y=[F(R+a,R-a),F(-2,R-a)]
    m=2*(isqrt(a*R)+1)*R.bit_length()
    t0,t1=[F(1)],y
    for _ in range(2,m+1):
        t0,t1=t1,poly_add(poly_mul(t1,y),t0,2,-1)
    h=[c/t1[0] for c in poly_mul(fs,t1)]
    f=poly_mul([F(1),F(-1,R)],poly_mul(h,h))
    assert f[0]==h[0]==1
    return h,f

filter_count=0
for a in range(1,5):
    for R in range(2*a,2*a+6):
        h,f=poly_filter(a,R)
        for j in range(1,R):
            assert 0<=poly_eval(f,j)<=F(4,R**(6*a))
        assert all(poly_eval(f,j)<=0 for j in range(R,3*R+2))
        # A sharp qualitative distinction: a genuinely tiny p and a far
        # tail cannot trigger an upward false positive with the linear sign.
        j=3*R
        assert poly_eval(h,j)**2>1
        assert max(F(0),min(F(1),poly_eval(f,j)))==0
        filter_count+=1

a,R=1,2
h,f=poly_filter(a,R)
# Collapse the ordered monomial expansion by the set of distinct sites:
# multiplication by D maps S to S union {i} for any i.
subset=[F(0)]*(1<<N)
cur={0:1}
for c in f:
    for mask,val in cur.items():
        subset[mask]+=c*val
    nxt=defaultdict(int)
    for mask,val in cur.items():
        for i in range(N):
            nxt[mask|(1<<i)]+=val
    cur=nxt

mom_checks=0
for _ in range(7):
    rho=kron([rng.choice(modes[1:]) for _ in range(N)])
    B=[rng.choice(modes[1:]) for _ in range(N)]
    comps=[add(I,P,1,-1) for P in B]
    K0=mm(mm(star(U),kron(B)),U)
    spec=[F(0)]*(N+1)
    proj_high=zero(D)
    for y in range(1<<N):
        P=kron([comps[i] if (y>>i)&1 else B[i] for i in range(N)])
        conj=mm(mm(star(U),P),U)
        weight=expval(conj,rho)
        assert weight.i==0 and weight.r>=0
        spec[y.bit_count()]+=weight.r
        if y.bit_count()>=R:
            proj_high=add(proj_high,conj)
    assert sum(spec)==1 and expval(K0,rho)==Q(spec[0])
    a_outer=mm(mm(proj_high,rho),K0)
    assert trace(mm(star(a_outer),a_outer))==Q(spec[0]*sum(spec[R:]))
    direct=sum(spec[j]*poly_eval(f,j) for j in range(N+1))
    synth=Q(0)
    for S,c in enumerate(subset):
        test=[comps[i] if (S>>i)&1 else I for i in range(N)]
        expanded=expand(gatesB,test)
        estimate=Q(0)
        for w,P in expanded:
            estimate+=w*expval(mm(mm(star(U_prev),kron(P)),U_prev),rho)
        reference=expval(mm(mm(star(U),kron(test)),U),rho)
        assert estimate==reference
        synth+=c*reference
    assert synth==Q(direct)
    mom_checks+=1

size_checks=0
for K in (2,3,4,10,80,2048,2**23,2**41):
    L=max(1,(K-1).bit_length())
    for r in (2,4,8,16,32):
        b=K**(r-1)*L
        lo,hi=0,K+L
        while hi-lo>1:
            m=(lo+hi)//2
            if m**r>=b:
                hi=m
            else:
                lo=m
        E=2048*hi
        assert hi**r>=b and (hi-1)**r<b
        assert E**r >= 2048**r * K**(r-1) * L
        assert E*E>=2048**2*K
        assert E > 11+2*(K+1).bit_length()
        size_checks+=1

print("PASS 40 exact Pauli-projector decompositions;",filter_count,
      "one-sided filters;",mom_checks,"full dense count/outer-product checks;",
      size_checks,"integer precision schedules")
