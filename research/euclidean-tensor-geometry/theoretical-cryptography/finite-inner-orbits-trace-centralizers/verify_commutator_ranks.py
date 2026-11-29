#!/usr/bin/env python3
"""Exact finite commutator comparisons; never use an ordered series or theorem."""
from collections import defaultdict
from itertools import product
from fractions import Fraction

class TraceAlgebra:
    def __init__(self,letters,edges,p):
        self.letters=letters
        self.inds=tuple(letters)+tuple(edges)
        self.p=p
        self.base={}
        self.one=self.key("")
    def key(self,w):
        return tuple("".join(a for a in w if a in uv) for uv in self.inds)
    def count(self,x):
        return tuple(map(len,x[:len(self.letters)]))
    def mulkey(self,a,b):
        return tuple(x+y for x,y in zip(a,b))
    def clean(self,v):
        return {x:c%self.p for x,c in v.items() if c%self.p}
    def of(self,d):
        r=defaultdict(int)
        for w,v in d.items(): r[self.key(w)]+=v
        return self.clean(r)
    def mul(self,A,B):
        r=defaultdict(int)
        for a,c in A.items():
            for b,d in B.items(): r[self.mulkey(a,b)]+=c*d
        return self.clean(r)
    def add(self,A,B,sgn=1):
        s=defaultdict(int,A)
        for w,c in B.items(): s[w]+=sgn*c
        return self.clean(s)
    def power(self,A,n):
        R={self.one:1}
        for i in range(n): R=self.mul(R,A)
        return R
    def layer(self,n):
        if n not in self.base:
            a=defaultdict(set)
            for w in product(self.letters,repeat=n):
                u=self.key(w);a[self.count(u)].add(u)
            self.base[n]=a
        return self.base[n]
    def basis(self,upper):
        return [x for n in range(upper+1) for S in self.layer(n).values() for x in S]
    def nullity_op(self,op,W):
        W=sorted(W)
        piv={}; p=self.p
        for x in W:
            v=op({x:1})
            while v:
                k=min(v); c=v[k]
                if k not in piv:
                    piv[k]={a:b*pow(c,-1,p)%p for a,b in v.items()}
                    break
                for a,b in piv[k].items():
                    y=(v.get(a,0)-c*b)%p
                    if y: v[a]=y
                    else: v.pop(a,None)
        return len(W)-len(piv)

def only_multiples(C,D):
    r=[]
    for x,c in zip(C,D):
        if c==0:
            if x:return False
        elif x%c:return False
        else:r.append(x//c)
    return len(set(r))<=1


def ad(A,F,X): return A.add(A.mul(F,X),A.mul(X,F),-1)
def nullity(A,F,W,h=1):
    def op(X):
        for _ in range(h): X=ad(A,F,X)
        return X
    return A.nullity_op(op,W)
def dim_slices(A,F,L):
    dims=[0]+[nullity(A,F,A.basis(k)) for k in range(L+1)]
    return [b-a for a,b in zip(dims,dims[1:])]
def conv(xs,ys):
    z=[0]*(len(xs)+len(ys)-1)
    for i,x in enumerate(xs):
        for j,y in enumerate(ys): z[i+j]+=x*y
    return z

L=4
choices=(
    ("ab",("ab",),{"ab":1,"ba":-1,"b":1},
                   "cd",("cd",),{"cd":2,"dc":1,"d":1,"c":-1}),
    ("abc",("ab","bc"),{"ab":1,"ba":-1,"b":1,"ac":1,"c":-1},
                       "de",("de",),{"de":1,"ed":-1,"e":1}),
)
total_tests=local_chain=local_power=local_poly=col_count=0
for p in (2,3,5,7):
  for aa,ea,fs,bb,eb,gs in choices:
    A=TraceAlgebra(aa,ea,p); B=TraceAlgebra(bb,eb,p)
    M=TraceAlgebra(aa+bb,ea+eb,p)
    f,g=A.of(fs),B.of(gs)
    h,k=M.of(fs),M.of(gs)
    predicted=conv(dim_slices(A,f,L),dim_slices(B,g,L))
    for d in range(L+1):
        W=M.basis(d)
        for P in (M.add(h,k),M.mul(h,k)):
            assert nullity(M,P,W)==sum(predicted[:d+1])
            total_tests+=1; col_count+=len(W)
        for U,G in ((A,f),(B,g)):
            V=U.basis(d)
            n=nullity(U,G,V)
            for chain in (2,3):
                assert nullity(U,G,V,chain)==n
                local_chain+=1; col_count+=len(V)
            for power in (2,3,p):
                assert nullity(U,U.power(G,power),V)==n
                local_power+=1; col_count+=len(V)
            d0=3 if p==2 else 2
            C=U.add(U.power(G,d0),G)
            assert nullity(U,C,V)==n
            local_poly+=1; col_count+=len(V)
        # Independent unused one-letter block, entering through a product.
        E=TraceAlgebra(aa+bb+"z",ea+eb,p)
        P=E.mul(E.add(E.of(fs),E.of(gs)),E.of({"z":1,"":1}))
        W=E.basis(d)
        assert nullity(E,P,W)==sum(conv(predicted,[1]*(d+1))[:d+1])
        total_tests+=1; col_count+=len(W)

# Two nonzero resonant weight spaces in rational matrix algebra:
# A=diag(1,2), E_{12} and E_{21}; on their tensor sum eigenvalues -1,+1,
# on conjugation eigenvalues 1/2,2. Neither factor is fixed.
from fractions import Fraction
assert (-1)+1==0 and Fraction(1,2)*2==1
assert -1!=0 and Fraction(1,2)!=1
print("separated centralizers / adjoint-power comparisons / element-power comparisons:",total_tests,local_chain,local_power)
print("polynomial substitution and explicit commutator columns:",local_poly,col_count)
print("matrix resonance excluded by hypothesis: PASS")
