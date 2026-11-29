#!/usr/bin/env python3
"""Independent determinant volumes, affine-flat tests and denominator tails."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from random import Random


def val(x,p):
    assert x
    e=0
    while x%p==0:x//=p;e+=1
    return e


def determinant(A):
    n=len(A); ans=0
    for s in permutations(range(n)):
        z=(-1)**sum(s[i]>s[j] for i in range(n) for j in range(i+1,n))
        for i,j in enumerate(s):
            z*=A[i][j]
            if not z:break
        ans+=z
    return ans


def rank(A,n):
    for d in reversed(range(1,min(n,len(A))+1)):
        if any(determinant([[A[i][j] for j in J] for i in I])
               for I in combinations(range(len(A)),d)
               for J in combinations(range(n),d)):
            return d
    return 0


class Model:
    def __init__(self,p,n,B):
        self.p,self.n,self.m,self.B=p,n,len(B),B
        m=self.m
        rows=[(i,r) for i,g in enumerate(B) for r in g]
        # m denotes the anchor row; m+1 denotes all unscaled identity rows.
        rows.append((m,(0,)*n+(1,)))
        rows.extend((m+1,tuple(int(i==j) for j in range(n+1))) for i in range(n+1))
        self.det_cost={}
        for S in combinations(rows,n+1):
            z=determinant([r for i,r in S])
            if z:
                C=tuple(sum(i==j for i,r in S) for j in range(m+1))
                a=val(z,p)
                self.det_cost[C]=min(a,self.det_cost.get(C,a))
        self.cache={}
        M=max([1]+[abs(a) for i,r in rows for a in r])
        self.H=(n+1)*(M.bit_length()+(n+1).bit_length())+1
        self.C=2*self.H+1
    def required(self,h):
        if h not in self.cache:
            dc=[]
            for j in (0,1):
                z=h+(j,)
                dc.append(max(sum(x*y for x,y in zip(C,z))-a
                              for C,a in self.det_cost.items()))
            assert dc[0]>=0 and dc[1]-dc[0] in (0,1)
            self.cache[h]=F(1,self.p**dc[0]) if dc[1]>dc[0] else F(0)
        return self.cache[h]
    def exact(self,h):
        if min(h)<0:return F(0)
        return sum((-1)**sum(b)*self.required(tuple(x+y for x,y in zip(h,b)))
                   for b in product((0,1),repeat=self.m))
    def rows(self,A,aug):
        return [r if aug else r[:-1] for i in A for r in self.B[i]]
    def rank(self,A,aug=False):
        return rank(self.rows(A,aug),self.n+aug)
    def active_dense(self):
        E=set(range(self.m));D=[]
        for s in range(1,self.m+1):
            for S in combinations(range(self.m),s):
                r=self.rank(S)
                if not r or self.rank(S,True)!=r:continue
                if any(self.rank(S+(j,),True)==r for j in E-set(S)):continue
                if any(self.rank(T)+self.rank(tuple(set(S)-set(T)))==r
                       for k in range(1,s) for T in combinations(S,k)):continue
                if not self.required(tuple(self.C if i in S else 0 for i in range(self.m))):continue
                D.append((S,r))
        return D
    def combine(self,h,D=None):
        if D is None:D=self.active_dense()
        coeff={(0,)*self.m:F(1)}
        for S,r in D:
            t=defaultdict(F,coeff)
            for v,w in coeff.items():
                h0=tuple(a+(i in S) for i,a in enumerate(v))
                t[h0]-=w*F(1,self.p**r)
            coeff=dict(t)
        return sum(a*self.exact(tuple(x-y for x,y in zip(h,d))) for d,a in coeff.items())


def controls():
    rng=Random(713405)
    cases=[
        (2,1,[[(1,0)],[(1,-4)]],[((0,),1),((1,),1)]),
        (3,2,[[(1,0,0)],[(1,3,-1)],[(2,3,-1)]],[((0,),1),((1,),1),((2,),1)]),
        (3,2,[[(1,0,0)],[(1,3,-3)],[(2,3,-3)]],[((0,),1),((1,),1),((2,),1),((0,1,2),2)]),
        (2,3,[[(1,0,0,0),(0,1,0,0)],[(0,1,0,0),(0,0,1,0)]],
         [((0,),2),((1,),2),((0,1),3)]),
        (3,2,[[(0,0,9)],[(1,0,0)]],[((1,),1)]),
    ]
    for i in range(24):
        p=(2,3,5)[i%3];n=2+i%2
        m=2+i%2
        C=[]
        for j in range(m):
            g=[]
            for _ in range(1+(i+j)%2):
                a=[rng.randrange(-3,4) for k in range(n)]
                if not any(a):a[0]=1
                b=0 if i%4<2 else rng.randrange(-2,3)
                g.append(tuple(a+[b]))
            C.append(g)
        cases.append((p,n,C,None))
    zero=small=nonzero=dense=0
    for p,n,C,want in cases:
        M=Model(p,n,C);D=M.active_dense()
        if want is not None:assert D==want,(D,want,C)
        B=(M.m+1)**2*M.C+len(D)
        for i in range(20):
            h=[rng.choice((0,1,2,B,B+1,B+3)) for j in C]
            h[i%M.m]=B+1+rng.randrange(6)
            assert M.combine(tuple(h),D)==0,(C,h,D)
            zero+=1
        for h in product(range(4),repeat=M.m):
            z=M.combine(h,D)
            nonzero+=z!=0
            small+=1
        dense+=len(D)
    return len(cases),dense,zero,small,nonzero


def nested():
    tot=0
    for p in (2,3,5):
        rows=[[(1,0,0,0)],[(0,1,0,0)],[(1,1,0,0)],[(0,0,1,0)]]
        M=Model(p,3,rows)
        D=M.active_dense()
        assert D==[((0,),1),((1,),1),((2,),1),((3,),1),((0,1,2),2)]
        # Independent construction: one normal parameter for the full
        # 3-line flat, its strict singleton, and the disjoint z flat.
        for k,l,w in product((0,1,2,12),(1,2,5,17),(0,2,5)):
            assert M.exact((k+l,k,k,w))==(1-F(1,p))**3*F(1,p**(2*k+l+w))
            tot+=1
    return tot


if __name__=="__main__":
    print("Arrangement panels / active denominator factors / high coefficient vanishings / low coefficients / low nonzeros:",*controls())
    print("Nested and independent scale-profile masses:",nested())
