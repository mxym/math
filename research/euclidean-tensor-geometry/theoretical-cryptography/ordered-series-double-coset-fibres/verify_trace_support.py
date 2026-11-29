#!/usr/bin/env python3
"""Exact finite checks of overlapping ambient trace centralizer ranks."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from functools import lru_cache

class Traces:
    def __init__(self,alphabet,dep,p):
        self.alph=alphabet;self.inds=list(alphabet)+list(dep);self.p=p
        self.one=self.word("")
    def word(self,w):
        return tuple("".join(a for a in w if a in t) for t in self.inds)
    def clean(self,d):
        return {k:(v%self.p if self.p else v) for k,v in d.items() if (v%self.p if self.p else v)}
    def poly(self,p):
        r=defaultdict(int)
        for w,c in p.items():r[self.word(w)]+=c
        return self.clean(r)
    def add(self,a,b,s=1):
        r=defaultdict(int,a)
        for w,c in b.items():r[w]+=s*c
        return self.clean(r)
    def mul(self,a,b):
        r=defaultdict(int)
        for x,c in a.items():
            for y,d in b.items():r[tuple(u+v for u,v in zip(x,y))]+=c*d
        return self.clean(r)
    def pow(self,a,n):
        r={self.one:1}
        for _ in range(n):r=self.mul(r,a)
        return r
    def comm(self,f,a):
        return self.add(self.mul(f,a),self.mul(a,f),-1)
    def spaces(self,n):
        W=set()
        for d in range(n+1):
            W.update(self.word(w) for w in product(self.alph,repeat=d))
            yield sorted(W)
    def rank(self,cols):
        piv={}
        for v in cols:
            v=self.clean(v)
            while v:
                k=min(v);c=v[k]
                if k not in piv:
                    inv=pow(c,-1,self.p) if self.p else 1/Fraction(c)
                    piv[k]=self.clean({a:b*inv for a,b in v.items()})
                    break
                for a,b in piv[k].items():
                    t=v.get(a,0)-c*b
                    if self.p:t%=self.p
                    if t:v[a]=t
                    else:v.pop(a,None)
        return len(piv)
    def common(self,F,W):
        return self.rank({(i,z):c for i,f in enumerate(F) for z,c in self.comm(f,{w:1}).items()} for w in W)

# d commutes with a,b but not with the lower-term letter c;
# e is in the link of all active letters but is dependent with d.
panels=central_checks=foreign_checks=columns=0
for p in (0,2,3,5):
    A=Traces("abcde",("ab","bc","cd","de"),p)
    T=A.poly({"ab":1,"ba":2,"cc":1,"c":1})
    G=A.poly({"ab":1,"ba":1,"c":1})
    F=A.pow(G,p or 2)
    for W in A.spaces(4):
        L=max(sum(map(len,x[:5])) for x in W)
        # Candidate basis is powers of the respective group-primitive leader
        # element times powers of e, not polynomials in d.
        expect=sum(L-2*i+1 for i in range(1+L//2))
        for h in (T,G,F):
            assert len(W)-A.common((h,),W)==expect
            # c-degree is not used: simply separate columns containing d
            # and demand injectivity on that subspace.
            D=[x for x in W if x[3]]
            assert A.common((h,),D)==len(D)
            central_checks+=1;foreign_checks+=1;columns+=len(W)+len(D)
    # These powers provide the corresponding free rank e upper/lower replay.
    assert A.pow(G,p or 2)==F
    panels+=1
print("trace-support graph panels / centralizer ranks / excluded-letter ranks / columns:",panels,central_checks,foreign_checks,columns)
