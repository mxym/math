#!/usr/bin/env python3
"""Exact finite diagonal-stratum tests using nonprimitive trace polynomials."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb

def clean(d,p):
    return {k:(v%p if p else v) for k,v in d.items() if (v%p if p else v)}

def add(a,b,s,p):
    r=defaultdict(int,a)
    for w,v in b.items():r[w]+=s*v
    return clean(r,p)

def mul(a,b,p):
    r=defaultdict(int)
    for x,v in a.items():
        for y,w in b.items():r[x+y]+=v*w
    return clean(r,p)

def rank(col,p):
    piv={}
    for r in col:
        r=clean(r,p)
        while r:
            k=min(r);v=r[k]
            if k not in piv:
                z=pow(v,-1,p) if p else 1/Fraction(v)
                piv[k]=clean({x:w*z for x,w in r.items()},p)
                break
            for x,w in piv[k].items():
                z=r.get(x,0)-v*w
                if p:z%=p
                if z:r[x]=z
                else:r.pop(x,None)
    return len(piv)

class Local:
    def __init__(self,f,p,d):
        self.f=f;self.p=p
        self.words=tuple("".join(w) for i in range(d+1) for w in product("ab",repeat=i))
    @lru_cache(None)
    def by(self,w,a,b):
        if a:
            r=self.by(w,a-1,b)
            return add(mul(self.f,r,self.p),mul(r,self.f,self.p),-1,self.p)
        if b:return mul(self.by(w,0,b-1),self.f,self.p)
        return {w:1}
    def central_dim(self):
        return len(self.words)-rank((self.by(w,1,0) for w in self.words),self.p)

def qminusq(Q,m,p):
    # Write Q(u)-Q(v) in variables a_i=u_i-v_i and t_i=v_i.
    h=defaultdict(int)
    for e,c in Q.items():
        for a in product(*(range(i+1) for i in e)):
            if not any(a):continue
            t=c
            for i,j in zip(e,a):t*=comb(i,j)
            h[a+tuple(i-j for i,j in zip(e,a))]+=t
    return clean(h,p)

def predict(fac,H,m):
    c=[u.central_dim() for u in fac]
    d=[len(u.words) for u in fac]
    n=0
    for z in product((False,True),repeat=m):
        # z_i is the off-diagonal axis indicator. The specialized H is zero
        # iff all monomials are killed on setting the diagonal a_i to zero.
        if any(all(z[i] or e[i]==0 for i in range(m)) for e in H):continue
        v=1
        for i in range(m):v*=d[i]-c[i] if z[i] else c[i]
        n+=v
    return n

def columns(fac,H,m,p):
    for w in product(*(u.words for u in fac)):
        r=defaultdict(int)
        for e,c in H.items():
            aa=[u.by(x,e[i],e[m+i]) for i,(u,x) in enumerate(zip(fac,w))]
            for words in product(*(list(x.items()) for x in aa)):
                v=c
                for _,a in words:v*=a
                r[tuple(x for x,_ in words)]+=v
        yield clean(r,p)

N=obs=poly=col_actual=0
for p in (0,2,3):
  a={"ab":1,"ba":1,"a":1,"aa":1,"aaa":1}
  b={"bb":1,"bbb":1,"b":1}
  c={"ab":2,"ba":1,"b":1,"aab":1,"aa":1}
  for (f,ds) in (((a,b),(2,2)),((a,c),(2,1)),((a,b,c),(1,1,1))):
    fac=[Local(x,p,d) for x,d in zip(f,ds)]
    m=len(fac)
    def exp(k,j=0):
        if m==2:return (k[0],k[1],j,0)
        return (k[0],k[1],k[2],j,0,0)
    if m==2:
        Hs=[{exp((1,1)):1},{exp((p or 2,0),1):1,exp((p or 2,0)):1},
            {exp((1,0),1):1,exp((0,1),1):-1},
            {exp((1,1)):1,exp((0,2),1):-1,exp((2,0)):1}]
        Qs=[{(1,1):1,(2,0):1,(0,2):-1,(0,1):1},
            {(p or 2,0):1,(0,p or 2):1},
            {(1,2):1,(2,1):-1,(0,1):1},
            {(2*(p or 2),0):1,(3,0):1,(1,0):1,(0,1):1}]
    else:
        Hs=[{exp((1,1,0)):1,exp((0,1,1)):1},
            {exp((1,1,1)):1,exp((1,0,1),1):-1},
            {exp((2,0,0),1):1,exp((0,2,0),1):-1,exp((0,0,2)):1}]
        Qs=[{(1,1,0):1,(0,1,1):1,(1,0,1):1},
            {(1,0,1):1,(0,0,2):-1}]
    Hs.extend(({}, {exp((0,)*m):1}))
    W=1
    for u in fac:W*=len(u.words)
    for kind,polys in (("diagonal",Hs),("commutator",Qs)):
        for h in polys:
            H=qminusq(h,m,p) if kind=="commutator" else clean(h,p)
            want=predict(fac,H,m)
            assert W-rank(columns(fac,H,m,p),p)==want,(kind,p,m,h,want)
            col_actual+=W
            if kind=="diagonal":obs+=1
            else:poly+=1
    N+=1
print("nonprimitive block panels / multiplier operators / mixed commutators / columns:",N,obs,poly,col_actual)
