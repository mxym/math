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

gtests=htests=changed=rational_tests=columns=0
for p in (0,2,3):
 for dep in (("ax","bx","cx","by"),("ax","cy","xy")):
    A=Traces("abcxy",dep,p)
    a,b,c,x,y=(A.poly({s:1}) for s in "abcxy")
    n=p or 1
    g=A.add(b,A.pow(a,n),-1)
    q=A.add(A.mul(A.pow(g,2),c),A.pow(c,5)) if not p else A.add(A.mul(g,A.pow(c,p)),c)
    num=q if p else A.add(A.mul(g,c),A.pow(c,2))
    den=A.add(A.pow(c,p or 1),{A.one:1})
    def fraction_op(w):
        z={w:1}
        return A.add(A.mul(A.mul(num,z),den),A.mul(A.mul(den,z),num),-1)
    # General multiplier after changing u_i = t_i + a_i:
    # (t_a+1) (ad_g)^h + (t_b^2+1) (ad_c-ad_a)^2.
    # Its coefficient ideal has the same radical as the two probe forms.
    f=A.add(c,a,-1)
    h=p or 2
    @lru_cache(None)
    def deriv(k,w):
        F=(g,f)[k]
        v={w:1}
        for _ in range(h if k==0 else 2):v=A.comm(F,v)
        return v
    def shift_operator(w):
        g1=deriv(0,w);g2=deriv(1,w)
        return A.add(A.add(g1,A.mul(g1,a)),A.add(g2,A.mul(g2,A.pow(b,2))))
    for W in A.spaces(3):
        both=A.common((g,c),W)
        assert A.common((q,),W)==both
        assert A.rank(fraction_op(w) for w in W)==both
        rational_tests+=1;columns+=len(W)
        assert A.rank(shift_operator(w) for w in W)==A.common((g,f),W)
        # The original independent parameters can be genuinely redundant.
        # Q'=(G_2-G_1^n) G_3 + G_3^2, G_2=b+a^n, reduces to b*c+c^2.
        gl=A.add(b,A.pow(a,n));g0=A.add(gl,A.pow(a,n),-1)
        q0=A.add(A.mul(g0,c),A.pow(c,2))
        assert A.common((q0,),W)==A.common((b,c),W)
        gtests+=1;htests+=1;changed+=1;columns+=6*len(W)
print("translation / rational translation / arbitrary multiplier / changed primitive coordinates / exact columns:",gtests,rational_tests,htests,changed,columns)
